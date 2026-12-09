-- SPDX-License-Identifier: GPL-3.0-only
-- CANDIDATE 02: replacement bootstrap, never apply after candidate 01.
-- No caller/runner installs this on an existing service.
-- Requires a quiescent database and a migration administrator; not role plane.
BEGIN;
CREATE ROLE pcc407_owner NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOBYPASSRLS;
CREATE ROLE pcc407_executor NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOBYPASSRLS;
GRANT pcc407_owner TO pcc407_executor;
CREATE SCHEMA pcc407 AUTHORIZATION pcc407_owner;
REVOKE ALL ON SCHEMA pcc407 FROM PUBLIC;
GRANT USAGE ON SCHEMA public TO pcc407_owner;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO pcc407_owner;
GRANT REFERENCES ON public.issues TO pcc407_owner;

-- Do not repair, merge or choose existing identities automatically.
DO $$ BEGIN
 IF EXISTS (SELECT 1 FROM pg_roles r WHERE pg_has_role('plane',r.oid,'MEMBER')
  AND (r.rolsuper OR r.rolcreaterole OR r.rolcreatedb OR r.rolreplication OR r.rolbypassrls
   OR r.rolname IN ('pg_execute_server_program','pg_write_server_files','pg_read_server_files')))
 THEN RAISE EXCEPTION 'PCC407_PRIVILEGED_APPLICATION_ROLE'; END IF;
 IF EXISTS (SELECT 1 FROM public.issues WHERE
   (external_source IS NULL)<>(external_id IS NULL)
   OR external_source='' OR external_id='') THEN
  RAISE EXCEPTION 'PCC407_INCOMPLETE_EXISTING_IDENTITY';
 END IF;
 IF EXISTS (SELECT 1 FROM public.issues
   WHERE external_source IS NOT NULL AND external_id IS NOT NULL
   GROUP BY workspace_id,project_id,external_source COLLATE "C",external_id COLLATE "C"
   HAVING count(*)>1) THEN RAISE EXCEPTION 'PCC407_DUPLICATE_EXISTING_IDENTITY'; END IF;
END $$;
ALTER TABLE public.issues ADD COLUMN pcc407_revision bigint NOT NULL DEFAULT 1
 CHECK (pcc407_revision>0);
CREATE UNIQUE INDEX pcc407_external_identity ON public.issues
 (workspace_id,project_id,external_source COLLATE "C",external_id COLLATE "C")
 WHERE external_source IS NOT NULL AND external_id IS NOT NULL;

SET LOCAL ROLE pcc407_owner;
CREATE TABLE pcc407.operations (
 workspace_id uuid NOT NULL, project_id uuid NOT NULL, operation_id uuid NOT NULL,
 request_bytes bytea NOT NULL, transaction_id xid8 NOT NULL DEFAULT pg_current_xact_id(),
 status integer CHECK(status BETWEEN 200 AND 499), result jsonb,
 PRIMARY KEY(workspace_id,project_id,operation_id),
 CHECK ((status IS NULL)=(result IS NULL))
);
CREATE TABLE pcc407.identities (
 workspace_id uuid NOT NULL, project_id uuid NOT NULL,
 external_source text COLLATE "C" NOT NULL CHECK(external_source<>''),
 external_id text COLLATE "C" NOT NULL CHECK(external_id<>''),
 remote_id uuid NOT NULL UNIQUE REFERENCES public.issues(id) DEFERRABLE INITIALLY DEFERRED,
 initial_request bytea NOT NULL, creation_operation uuid NOT NULL,
 tombstone boolean NOT NULL DEFAULT false,
 PRIMARY KEY(workspace_id,project_id,external_source,external_id),
 FOREIGN KEY(workspace_id,project_id,creation_operation)
  REFERENCES pcc407.operations DEFERRABLE INITIALLY DEFERRED
);
CREATE TABLE pcc407.contexts (
 transaction_id xid8 NOT NULL DEFAULT pg_current_xact_id(),
 workspace_id uuid NOT NULL, project_id uuid NOT NULL, operation_id uuid NOT NULL,
 remote_id uuid NOT NULL REFERENCES public.issues(id) DEFERRABLE INITIALLY DEFERRED,
 touched boolean NOT NULL DEFAULT false,
 inserted boolean NOT NULL DEFAULT false CHECK(NOT inserted OR touched),
 PRIMARY KEY(transaction_id,remote_id),
 UNIQUE(transaction_id,workspace_id,project_id,operation_id),
 FOREIGN KEY(workspace_id,project_id,operation_id) REFERENCES pcc407.operations
);
CREATE TABLE pcc407.outbox (
 event_id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
 workspace_id uuid NOT NULL, project_id uuid NOT NULL, operation_id uuid NOT NULL,
 kind text NOT NULL CHECK(kind='ISSUE_MUTATED'), payload jsonb NOT NULL,
 UNIQUE(workspace_id,project_id,operation_id,kind),
 FOREIGN KEY(workspace_id,project_id,operation_id) REFERENCES pcc407.operations
);
REVOKE ALL ON ALL TABLES IN SCHEMA pcc407 FROM PUBLIC;

CREATE FUNCTION pcc407.immutable_receipt() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF TG_OP='DELETE' OR OLD.status IS NOT NULL THEN
  RAISE EXCEPTION 'PCC407_IMMUTABLE_RECEIPT'; END IF;
 IF (NEW.workspace_id,NEW.project_id,NEW.operation_id,NEW.request_bytes,NEW.transaction_id)
  IS DISTINCT FROM (OLD.workspace_id,OLD.project_id,OLD.operation_id,OLD.request_bytes,OLD.transaction_id)
 THEN RAISE EXCEPTION 'PCC407_IMMUTABLE_REQUEST'; END IF;
 RETURN NEW;
END $$;
CREATE TRIGGER immutable_receipt BEFORE UPDATE OR DELETE ON pcc407.operations
 FOR EACH ROW EXECUTE FUNCTION pcc407.immutable_receipt();
CREATE FUNCTION pcc407.terminal_receipt() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF EXISTS (SELECT 1 FROM pcc407.operations WHERE workspace_id=NEW.workspace_id
  AND project_id=NEW.project_id AND operation_id=NEW.operation_id AND status IS NULL)
 THEN RAISE EXCEPTION 'PCC407_PENDING_AT_COMMIT'; END IF;
 RETURN NULL;
END $$;
CREATE CONSTRAINT TRIGGER terminal_receipt AFTER INSERT OR UPDATE ON pcc407.operations
 DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION pcc407.terminal_receipt();
CREATE FUNCTION pcc407.permanent_identity() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF TG_OP='DELETE' THEN
  -- A never-committed, untouched creation claim may be cancelled by rejection.
  IF EXISTS (SELECT 1 FROM pcc407.operations o JOIN pcc407.contexts c
    USING(workspace_id,project_id,operation_id)
    WHERE o.workspace_id=OLD.workspace_id AND o.project_id=OLD.project_id
     AND o.operation_id=OLD.creation_operation AND o.status IS NULL
     AND o.transaction_id=pg_current_xact_id() AND c.transaction_id=pg_current_xact_id()
     AND c.remote_id=OLD.remote_id AND NOT c.touched AND NOT c.inserted)
  THEN RETURN OLD; END IF;
  RAISE EXCEPTION 'PCC407_PERMANENT_IDENTITY';
 END IF;
 IF (to_jsonb(NEW)-'tombstone') IS DISTINCT FROM (to_jsonb(OLD)-'tombstone')
  OR (OLD.tombstone AND NOT NEW.tombstone)
 THEN RAISE EXCEPTION 'PCC407_PERMANENT_IDENTITY'; END IF;
 RETURN NEW;
END $$;
CREATE TRIGGER permanent_identity BEFORE UPDATE OR DELETE ON pcc407.identities
 FOR EACH ROW EXECUTE FUNCTION pcc407.permanent_identity();

CREATE FUNCTION pcc407.context_guard() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF NOT EXISTS (SELECT 1 FROM pcc407.operations o WHERE
  (o.workspace_id,o.project_id,o.operation_id)=(OLD.workspace_id,OLD.project_id,OLD.operation_id)
  AND o.transaction_id=pg_current_xact_id() AND o.status IS NULL)
 THEN RAISE EXCEPTION 'PCC407_CONTEXT_CLOSED'; END IF;
 IF TG_OP='DELETE' THEN
  IF OLD.touched OR OLD.inserted THEN RAISE EXCEPTION 'PCC407_CONTEXT_EFFECT_RECORDED'; END IF;
  RETURN OLD;
 END IF;
 IF (NEW.transaction_id,NEW.workspace_id,NEW.project_id,NEW.operation_id,NEW.remote_id)
  IS DISTINCT FROM (OLD.transaction_id,OLD.workspace_id,OLD.project_id,OLD.operation_id,OLD.remote_id)
  OR (OLD.touched AND NOT NEW.touched) OR (OLD.inserted AND NOT NEW.inserted)
 THEN RAISE EXCEPTION 'PCC407_CONTEXT_IMMUTABLE'; END IF;
 RETURN NEW;
END $$;
CREATE TRIGGER context_guard BEFORE UPDATE OR DELETE ON pcc407.contexts
 FOR EACH ROW EXECUTE FUNCTION pcc407.context_guard();

CREATE FUNCTION pcc407.identity_creation_proof() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE i pcc407.identities; root public.issues;
BEGIN
 -- Re-read final state: a rejected reservation can have been deleted in this TX.
 SELECT * INTO i FROM pcc407.identities WHERE
  (workspace_id,project_id,external_source,external_id)=
  (NEW.workspace_id,NEW.project_id,NEW.external_source,NEW.external_id);
 IF NOT FOUND THEN RETURN NULL; END IF;
 SELECT * INTO STRICT root FROM public.issues WHERE id=i.remote_id;
 IF (root.workspace_id,root.project_id,root.external_source,root.external_id)
  IS DISTINCT FROM (i.workspace_id,i.project_id,i.external_source,i.external_id)
  OR (root.deleted_at IS NOT NULL) IS DISTINCT FROM i.tombstone
 THEN RAISE EXCEPTION 'PCC407_IDENTITY_RESOURCE_MISMATCH'; END IF;
 IF NOT EXISTS (SELECT 1 FROM pcc407.operations o JOIN pcc407.contexts c
   USING(workspace_id,project_id,operation_id)
   JOIN pcc407.outbox e USING(workspace_id,project_id,operation_id)
   WHERE (o.workspace_id,o.project_id,o.operation_id)=
    (i.workspace_id,i.project_id,i.creation_operation)
    AND o.status=201 AND o.request_bytes=i.initial_request
    AND o.result->>'remote_id'=i.remote_id::text AND o.result->>'revision'='1'
    AND e.kind='ISSUE_MUTATED' AND e.payload=o.result
    AND c.transaction_id=o.transaction_id AND c.remote_id=i.remote_id
    AND c.touched AND c.inserted)
 THEN RAISE EXCEPTION 'PCC407_IDENTITY_CREATION_REQUIRED'; END IF;
 RETURN NULL;
END $$;
CREATE CONSTRAINT TRIGGER identity_creation_proof AFTER INSERT OR UPDATE ON pcc407.identities
 DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION pcc407.identity_creation_proof();

-- INSERT proof is recorded AFTER the row exists, not by a BEFORE trigger.
-- In particular, INSERT ... ON CONFLICT DO NOTHING is not a creation proof.
CREATE FUNCTION pcc407.note_insert() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF NEW.external_source IS NOT NULL THEN
  UPDATE pcc407.contexts SET inserted=true WHERE transaction_id=pg_current_xact_id()
   AND remote_id=NEW.id;
 END IF;
 RETURN NULL;
END $$;

-- One committed revision per operation, even when native ORM performs multiple saves.
CREATE FUNCTION pcc407.issue_guard() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE item public.issues; active pcc407.contexts; protected boolean;
BEGIN
 IF TG_OP='INSERT' THEN item:=NEW; ELSE item:=OLD; END IF;
 protected:=item.external_source IS NOT NULL OR item.external_id IS NOT NULL;
 IF TG_OP='UPDATE' THEN
  protected:=protected OR NEW.external_source IS NOT NULL OR NEW.external_id IS NOT NULL;
 END IF;
 IF TG_OP='DELETE' THEN
  IF protected THEN RAISE EXCEPTION 'PCC407_TOMBSTONE_REQUIRED'; END IF;
  RETURN OLD;
 END IF;
 IF TG_OP='UPDATE' AND protected AND OLD.deleted_at IS NOT NULL AND NEW.deleted_at IS NULL THEN
  RAISE EXCEPTION 'PCC407_TOMBSTONE_PERMANENT'; END IF;
 IF (NEW.external_source IS NULL)<>(NEW.external_id IS NULL)
  OR NEW.external_source='' OR NEW.external_id='' THEN
  RAISE EXCEPTION 'PCC407_INCOMPLETE_IDENTITY'; END IF;
 IF protected THEN
  IF current_user<>'pcc407_owner' THEN
   RAISE EXCEPTION USING ERRCODE='42501',MESSAGE='PCC407_PROTOCOL_REQUIRED'; END IF;
  IF TG_OP='UPDATE' AND (OLD.workspace_id,OLD.project_id,OLD.external_source,OLD.external_id)
   IS DISTINCT FROM (NEW.workspace_id,NEW.project_id,NEW.external_source,NEW.external_id)
  THEN RAISE EXCEPTION 'PCC407_IDENTITY_IMMUTABLE'; END IF;
  SELECT c.* INTO active FROM pcc407.contexts c JOIN pcc407.operations o
   USING(workspace_id,project_id,operation_id)
   WHERE c.transaction_id=pg_current_xact_id() AND c.remote_id=NEW.id
    AND o.transaction_id=pg_current_xact_id() AND o.status IS NULL;
  IF NOT FOUND THEN RAISE EXCEPTION 'PCC407_ACTIVE_OPERATION_REQUIRED'; END IF;
  IF NOT EXISTS (SELECT 1 FROM pcc407.identities i WHERE i.remote_id=NEW.id
   AND (i.workspace_id,i.project_id,i.external_source,i.external_id)=
       (NEW.workspace_id,NEW.project_id,NEW.external_source,NEW.external_id)
   AND (TG_OP<>'INSERT' OR i.creation_operation=active.operation_id))
  THEN RAISE EXCEPTION 'PCC407_IDENTITY_RESERVATION_REQUIRED'; END IF;
 END IF;
 IF TG_OP='INSERT' THEN NEW.pcc407_revision:=1;
 ELSE
  IF NEW.pcc407_revision<>OLD.pcc407_revision THEN RAISE EXCEPTION 'PCC407_REVISION_MANAGED'; END IF;
  NEW.pcc407_revision:=OLD.pcc407_revision+CASE WHEN protected AND active.touched THEN 0 ELSE 1 END;
 END IF;
 IF protected AND NEW.deleted_at IS NOT NULL THEN
  UPDATE pcc407.identities SET tombstone=true WHERE remote_id=NEW.id;
 END IF;
 IF protected THEN UPDATE pcc407.contexts SET touched=true
  WHERE transaction_id=pg_current_xact_id() AND remote_id=NEW.id; END IF;
 RETURN NEW;
END $$;

CREATE FUNCTION pcc407.related_guard() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE row_data jsonb; old_data jsonb; root_id uuid; col text; ids uuid[]:='{}';
BEGIN
 IF TG_TABLE_NAME='issues' AND TG_OP='UPDATE' AND
  (to_jsonb(NEW)->'parent_id') IS NOT DISTINCT FROM (to_jsonb(OLD)->'parent_id')
  AND (to_jsonb(NEW)->'id') IS NOT DISTINCT FROM (to_jsonb(OLD)->'id')
 THEN RETURN NEW; END IF;
 IF TG_OP<>'DELETE' THEN row_data:=to_jsonb(NEW); END IF;
 IF TG_OP<>'INSERT' THEN old_data:=to_jsonb(OLD); END IF;
 FOREACH col IN ARRAY TG_ARGV LOOP
  IF row_data->>col IS NOT NULL THEN ids:=array_append(ids,(row_data->>col)::uuid); END IF;
  IF old_data->>col IS NOT NULL THEN ids:=array_append(ids,(old_data->>col)::uuid); END IF;
 END LOOP;
 FOR root_id IN SELECT DISTINCT unnest(ids) ORDER BY 1 LOOP
  -- Lock/version root before a relation changes. Protected roots require active protocol.
  UPDATE public.issues SET updated_at=updated_at WHERE issues.id=root_id;
 END LOOP;
 IF TG_OP='DELETE' THEN RETURN OLD; END IF;
 RETURN NEW;
END $$;
-- Recheck classification at commit: the parent can appear AFTER BEFORE-trigger time.
CREATE FUNCTION pcc407.related_final_guard() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE row_data jsonb; root public.issues; predicate text;
 root_id uuid; col text; ids uuid[]:='{}';
BEGIN
 -- BEFORE already gated existing old references. Only final live references
 -- can attach a row to a parent that appeared later in this transaction window.
 IF TG_OP='DELETE' THEN RETURN NULL; END IF;
 IF TG_TABLE_NAME='issues' AND TG_OP='UPDATE' AND
  (to_jsonb(NEW)->'parent_id') IS NOT DISTINCT FROM (to_jsonb(OLD)->'parent_id')
  AND (to_jsonb(NEW)->'id') IS NOT DISTINCT FROM (to_jsonb(OLD)->'id')
 THEN RETURN NULL; END IF;
 -- Re-read by primary key: ignore deleted rows and validate final FK values,
 -- including when a later update replaced the tuple after this trigger event.
 SELECT string_agg(format('t.%1$I=($1::%2$s).%1$I',a.attname,TG_RELID::regclass),
                   ' AND ' ORDER BY k.position) INTO predicate
 FROM pg_index i CROSS JOIN LATERAL unnest(i.indkey) WITH ORDINALITY k(attnum,position)
 JOIN pg_attribute a ON a.attrelid=i.indrelid AND a.attnum=k.attnum
 WHERE i.indrelid=TG_RELID AND i.indisprimary AND k.position<=i.indnkeyatts;
 IF predicate IS NULL THEN RAISE EXCEPTION 'PCC407_DEPENDENT_PRIMARY_KEY_REQUIRED'; END IF;
 EXECUTE format('SELECT to_jsonb(t) FROM %s t WHERE %s',TG_RELID::regclass,predicate)
  INTO row_data USING NEW;
 IF row_data IS NULL THEN RETURN NULL; END IF;
 FOREACH col IN ARRAY TG_ARGV LOOP
  IF row_data->>col IS NOT NULL THEN ids:=array_append(ids,(row_data->>col)::uuid); END IF;
 END LOOP;
 FOR root_id IN SELECT DISTINCT unnest(ids) ORDER BY 1 LOOP
  SELECT * INTO root FROM public.issues WHERE issues.id=root_id FOR KEY SHARE;
  IF NOT FOUND THEN
   RAISE EXCEPTION USING ERRCODE='23503',MESSAGE='PCC407_REFERENCED_ROOT_NOT_VISIBLE';
  END IF;
  IF root.external_source IS NOT NULL OR root.external_id IS NOT NULL THEN
   IF current_user<>'pcc407_owner' THEN
    RAISE EXCEPTION USING ERRCODE='42501',MESSAGE='PCC407_DEFERRED_PROTOCOL_REQUIRED';
   END IF;
   IF NOT EXISTS (SELECT 1 FROM pcc407.contexts c JOIN pcc407.operations o
    USING(workspace_id,project_id,operation_id)
    WHERE c.transaction_id=pg_current_xact_id() AND o.transaction_id=c.transaction_id
     AND c.remote_id=root_id AND c.touched AND o.status IN (200,201)
     AND (c.workspace_id,c.project_id)=(root.workspace_id,root.project_id))
   THEN RAISE EXCEPTION 'PCC407_DEFERRED_PROTOCOL_REQUIRED'; END IF;
  END IF;
 END LOOP;
 RETURN NULL;
END $$;
RESET ROLE;
-- The old application must not retain schema/database-owner escape hatches.
DO $$ BEGIN EXECUTE format('ALTER DATABASE %I OWNER TO pcc407_owner',current_database()); END $$;
ALTER SCHEMA public OWNER TO pcc407_owner;
REVOKE CREATE ON SCHEMA public FROM PUBLIC,plane;
GRANT USAGE ON SCHEMA public TO plane;
ALTER TABLE public.issues OWNER TO pcc407_owner;
GRANT SELECT,INSERT,UPDATE,DELETE ON public.issues TO plane;
CREATE TRIGGER pcc407_issue_guard BEFORE INSERT OR UPDATE OR DELETE ON public.issues
 FOR EACH ROW EXECUTE FUNCTION pcc407.issue_guard();
CREATE TRIGGER pcc407_note_insert AFTER INSERT ON public.issues
 FOR EACH ROW EXECUTE FUNCTION pcc407.note_insert();
CREATE TRIGGER pcc407_parent_guard BEFORE INSERT OR UPDATE OF parent_id,id OR DELETE ON public.issues
 FOR EACH ROW EXECUTE FUNCTION pcc407.related_guard('parent_id');
CREATE CONSTRAINT TRIGGER pcc407_parent_final_guard AFTER INSERT OR UPDATE OR DELETE ON public.issues
 DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION pcc407.related_final_guard('parent_id');
-- Conservatively guard every direct referencing table. No guessed append-only exemption.
DO $$ DECLARE r record; args text; BEGIN
 FOR r IN SELECT c.oid,c.oid::regclass relation FROM pg_class c
  JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname='public'
  AND c.oid<> 'public.issues'::regclass AND EXISTS (
   SELECT 1 FROM pg_constraint k WHERE k.conrelid=c.oid
    AND k.confrelid='public.issues'::regclass AND k.contype='f') LOOP
  SELECT string_agg(quote_literal(a.attname),',' ORDER BY a.attname) INTO args
  FROM pg_attribute a WHERE a.attrelid=r.oid AND a.attnum IN (
   SELECT unnest(k.conkey) FROM pg_constraint k WHERE k.conrelid=r.oid
    AND k.confrelid='public.issues'::regclass AND k.contype='f');
  EXECUTE format('ALTER TABLE %s OWNER TO pcc407_owner',r.relation);
  EXECUTE format('GRANT SELECT,INSERT,UPDATE,DELETE ON %s TO plane',r.relation);
  EXECUTE format('CREATE TRIGGER pcc407_related_guard BEFORE INSERT OR UPDATE OR DELETE ON %s FOR EACH ROW EXECUTE FUNCTION pcc407.related_guard(%s)',r.relation,args);
  EXECUTE format('CREATE CONSTRAINT TRIGGER pcc407_related_final_guard AFTER INSERT OR UPDATE OR DELETE ON %s DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION pcc407.related_final_guard(%s)',r.relation,args);
 END LOOP;
END $$;
SET LOCAL ROLE pcc407_owner;

CREATE FUNCTION pcc407.reserve_operation(w uuid,p uuid,op uuid,request bytea) RETURNS jsonb
 LANGUAGE plpgsql AS $$ DECLARE row pcc407.operations; BEGIN
 INSERT INTO pcc407.operations(workspace_id,project_id,operation_id,request_bytes)
  VALUES(w,p,op,request) ON CONFLICT DO NOTHING;
 SELECT * INTO STRICT row FROM pcc407.operations WHERE workspace_id=w AND project_id=p
  AND operation_id=op FOR UPDATE;
 IF row.request_bytes<>request THEN RETURN jsonb_build_object('status',409,'conflict','UUID_REUSED'); END IF;
 IF row.status IS NOT NULL THEN RETURN jsonb_build_object('status',row.status,'result',row.result,'historical',true); END IF;
 RETURN jsonb_build_object('pending',true);
END $$;
CREATE FUNCTION pcc407.finish_operation(w uuid,p uuid,op uuid,code integer,body jsonb) RETURNS jsonb
 LANGUAGE plpgsql AS $$ DECLARE ctx pcc407.contexts; rev bigint; creation_claim boolean; BEGIN
 IF code IS NULL OR code NOT BETWEEN 200 AND 499 OR jsonb_typeof(body) IS DISTINCT FROM 'object' THEN
  RAISE EXCEPTION 'PCC407_TERMINAL_RESULT_REQUIRED'; END IF;
 PERFORM 1 FROM pcc407.operations WHERE workspace_id=w AND project_id=p AND operation_id=op
  AND transaction_id=pg_current_xact_id() AND status IS NULL FOR UPDATE;
 IF NOT FOUND THEN RAISE EXCEPTION 'PCC407_NEW_OPERATION_REQUIRED'; END IF;
 SELECT * INTO ctx FROM pcc407.contexts WHERE workspace_id=w AND project_id=p
  AND operation_id=op AND transaction_id=pg_current_xact_id();
 SELECT EXISTS (SELECT 1 FROM pcc407.identities WHERE
  (workspace_id,project_id,creation_operation)=(w,p,op)) INTO creation_claim;
 IF creation_claim THEN
  IF code>=400 AND NOT coalesce(ctx.touched,false) THEN
   DELETE FROM pcc407.identities WHERE
    (workspace_id,project_id,creation_operation)=(w,p,op);
   DELETE FROM pcc407.contexts WHERE transaction_id=pg_current_xact_id()
    AND (workspace_id,project_id,operation_id)=(w,p,op);
  ELSIF code<>201 OR NOT coalesce(ctx.inserted,false) THEN
   RAISE EXCEPTION 'PCC407_CREATION_PROOF_REQUIRED';
  END IF;
 END IF;
 IF coalesce(ctx.touched,false) THEN
  IF code NOT BETWEEN 200 AND 299 THEN RAISE EXCEPTION 'PCC407_EFFECT_WITH_REJECTION'; END IF;
  IF NOT creation_claim AND code<>200 THEN RAISE EXCEPTION 'PCC407_PATCH_STATUS_REQUIRED'; END IF;
  SELECT pcc407_revision INTO STRICT rev FROM public.issues WHERE id=ctx.remote_id;
  body:=body||jsonb_build_object('remote_id',ctx.remote_id,'revision',rev);
  INSERT INTO pcc407.outbox(workspace_id,project_id,operation_id,kind,payload)
   VALUES(w,p,op,'ISSUE_MUTATED',body);
 ELSIF code=201 THEN RAISE EXCEPTION 'PCC407_CREATION_WITHOUT_EFFECT'; END IF;
 UPDATE pcc407.operations SET status=code,result=body
  WHERE workspace_id=w AND project_id=p AND operation_id=op;
 RETURN jsonb_build_object('status',code,'result',body);
END $$;
CREATE FUNCTION pcc407.reserve_identity(w uuid,p uuid,op uuid,src text,key text,rid uuid)
 RETURNS jsonb LANGUAGE plpgsql AS $$ DECLARE request bytea; i pcc407.identities; BEGIN
 SELECT request_bytes INTO STRICT request FROM pcc407.operations WHERE workspace_id=w
  AND project_id=p AND operation_id=op AND status IS NULL AND transaction_id=pg_current_xact_id();
 INSERT INTO pcc407.identities VALUES(w,p,src,key,rid,request,op,false) ON CONFLICT DO NOTHING;
 SELECT * INTO STRICT i FROM pcc407.identities WHERE workspace_id=w AND project_id=p
  AND external_source=src AND external_id=key FOR UPDATE;
 IF i.creation_operation<>op THEN
  IF i.tombstone THEN RETURN pcc407.finish_operation(w,p,op,410,'{"reason":"TOMBSTONE"}'); END IF;
  IF i.initial_request<>request THEN RETURN pcc407.finish_operation(w,p,op,409,'{"reason":"IDENTITY_CONFLICT"}'); END IF;
  RETURN pcc407.finish_operation(w,p,op,200,jsonb_build_object('remote_id',i.remote_id,'creation_operation',i.creation_operation,'alias',true));
 END IF;
 INSERT INTO pcc407.contexts(workspace_id,project_id,operation_id,remote_id) VALUES(w,p,op,rid);
 RETURN jsonb_build_object('pending',true,'remote_id',rid);
END $$;
CREATE FUNCTION pcc407.lock_revision(w uuid,p uuid,op uuid,rid uuid,expected bigint)
 RETURNS jsonb LANGUAGE plpgsql AS $$ DECLARE i pcc407.identities; rev bigint; BEGIN
 PERFORM 1 FROM pcc407.operations WHERE workspace_id=w AND project_id=p AND operation_id=op
  AND status IS NULL AND transaction_id=pg_current_xact_id();
 IF NOT FOUND THEN RAISE EXCEPTION 'PCC407_NEW_OPERATION_REQUIRED'; END IF;
 SELECT * INTO i FROM pcc407.identities WHERE workspace_id=w AND project_id=p AND remote_id=rid FOR UPDATE;
 IF NOT FOUND THEN RETURN pcc407.finish_operation(w,p,op,404,'{"reason":"NOT_FOUND"}'); END IF;
 IF i.tombstone THEN RETURN pcc407.finish_operation(w,p,op,410,'{"reason":"TOMBSTONE"}'); END IF;
 SELECT pcc407_revision INTO STRICT rev FROM public.issues WHERE id=rid FOR UPDATE;
 IF expected IS NULL THEN RETURN pcc407.finish_operation(w,p,op,428,'{"reason":"REVISION_REQUIRED"}'); END IF;
 IF expected<>rev THEN RETURN pcc407.finish_operation(w,p,op,412,'{"reason":"STALE_REVISION"}'); END IF;
 INSERT INTO pcc407.contexts(workspace_id,project_id,operation_id,remote_id) VALUES(w,p,op,rid);
 RETURN jsonb_build_object('pending',true,'revision',rev);
END $$;
-- Functions are invoker-only. Only a separate, not-yet-enabled executor can SET ROLE.
REVOKE ALL ON ALL FUNCTIONS IN SCHEMA pcc407 FROM PUBLIC;
GRANT USAGE ON SCHEMA pcc407 TO plane;
GRANT EXECUTE ON FUNCTION pcc407.issue_guard(),pcc407.related_guard(),pcc407.related_final_guard() TO plane;
RESET ROLE;
COMMIT;
