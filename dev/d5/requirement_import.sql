-- SPDX-License-Identifier: GPL-3.0-only
-- Development first-import handler. Caller must reconstruct the candidate and
-- review the exact plan digest; no independent approval is manufactured here.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL statement_timeout = '15s';
SET LOCAL lock_timeout = '3s';
-- Serialize schema setup too; simultaneous first calls must not race on DDL.
SELECT pg_advisory_xact_lock(hashtextextended('d5_import:first_import_schema',0));
CREATE SCHEMA IF NOT EXISTS d5_import;
REVOKE ALL ON SCHEMA d5_import FROM PUBLIC;
CREATE TABLE IF NOT EXISTS d5_import.capture_blobs (
 sha256 text PRIMARY KEY, bytes bytea NOT NULL, capture_grade text NOT NULL,
 CHECK (encode(public.digest(bytes,'sha256'),'hex')=sha256)
);
CREATE TABLE IF NOT EXISTS d5_import.receipts (
 project_id uuid NOT NULL REFERENCES public.projects(id), proposal_id uuid NOT NULL,
 plan_sha256 text NOT NULL, candidate_sha256 text NOT NULL, receipt jsonb NOT NULL,
 PRIMARY KEY(project_id,proposal_id)
);
CREATE TABLE IF NOT EXISTS d5_import.projection_intents (
 project_id uuid NOT NULL REFERENCES public.projects(id), proposal_id uuid NOT NULL,
 requirement_id uuid NOT NULL REFERENCES public.requirements(id),
 state text NOT NULL CHECK(state='BLOCKED_REVIEW'), payload jsonb NOT NULL,
 PRIMARY KEY(project_id,proposal_id,requirement_id)
);
REVOKE ALL ON ALL TABLES IN SCHEMA d5_import FROM PUBLIC;
CREATE TEMP TABLE d5_import_request(payload jsonb, plan_sha256 text, approved_sha256 text) ON COMMIT DROP;
INSERT INTO d5_import_request VALUES (:'plan'::jsonb,
 encode(public.digest(convert_to(:'plan','UTF8'),'sha256'),'hex'), :'approved_plan_sha256');
DO $import$
DECLARE
 request record; p jsonb; old d5_import.receipts%ROWTYPE; item jsonb; link jsonb;
 project_uuid uuid; proposal_uuid uuid;
BEGIN
 SELECT * INTO STRICT request FROM d5_import_request; p := request.payload;
 IF request.plan_sha256 IS DISTINCT FROM request.approved_sha256 OR p->>'schema' IS DISTINCT FROM 'd5.reviewed-first-import.v1'
    OR p->>'state' IS DISTINCT FROM 'PREPARED_NOT_ADMITTED' THEN
   RAISE EXCEPTION 'EXACT_REVIEWED_PLAN_REQUIRED';
 END IF;
 project_uuid := (p->'project'->>'id')::uuid; proposal_uuid := (p->>'proposal_id')::uuid;
 PERFORM pg_advisory_xact_lock(hashtextextended(project_uuid::text||':'||proposal_uuid::text,0));
 SELECT * INTO old FROM d5_import.receipts WHERE project_id=project_uuid AND proposal_id=proposal_uuid;
 IF FOUND THEN
   IF old.plan_sha256 IS DISTINCT FROM request.plan_sha256 THEN RAISE EXCEPTION 'IDEMPOTENCY_PAYLOAD_CONFLICT'; END IF;
   RETURN;
 END IF;
 LOCK TABLE public.projects, public.source_documents, public.source_revisions,
   public.requirements, public.requirement_sources IN SHARE ROW EXCLUSIVE MODE;
 -- Closed first-import scope: no existing Drive alias or entity can be adopted.
 IF EXISTS(SELECT 1 FROM public.projects) OR EXISTS(SELECT 1 FROM public.source_documents)
    OR EXISTS(SELECT 1 FROM public.requirements) OR EXISTS(SELECT 1 FROM public.external_bindings) THEN
   RAISE EXCEPTION 'FIRST_IMPORT_TARGET_NOT_EMPTY';
 END IF;
 IF jsonb_typeof(p->'sources') IS DISTINCT FROM 'array'
    OR jsonb_typeof(p->'requirements') IS DISTINCT FROM 'array' THEN
   RAISE EXCEPTION 'CLOSED_DRAFT_IMPORT_SCOPE_REQUIRED';
 END IF;
 IF p->'project'->>'status' IS DISTINCT FROM 'PAUSED' OR p->'project'->>'workflow_type' IS DISTINCT FROM 'DRIVE_PLANE'
    OR jsonb_array_length(p->'sources')<>3 OR jsonb_array_length(p->'requirements')<>6 THEN
   RAISE EXCEPTION 'CLOSED_DRAFT_IMPORT_SCOPE_REQUIRED';
 END IF;
 INSERT INTO public.projects(id,code,name,workflow_type,status,priority,priority_weight_override,deferral_allowed,row_version)
 VALUES(project_uuid,p->'project'->>'code',p->'project'->>'name','DRIVE_PLANE','PAUSED',
   p->'project'->>'priority',NULL,(p->'project'->>'deferral_allowed')::boolean,0);
 FOR item IN SELECT value FROM jsonb_array_elements(p->'sources') LOOP
   INSERT INTO d5_import.capture_blobs VALUES(item->>'sha256',decode(item->>'bytes_base64','base64'),item->>'capture_grade');
   INSERT INTO public.source_documents(id,project_id,source_type,source_uri,current_revision_id)
   VALUES((item->>'document_id')::uuid,project_uuid,'GOOGLE_DRIVE',item->>'source_uri',NULL);
   INSERT INTO public.source_revisions(id,document_id,external_revision,sha256,content_ref)
   VALUES((item->>'revision_id')::uuid,(item->>'document_id')::uuid,NULL,item->>'sha256',item->>'content_ref');
 END LOOP;
 FOR item IN SELECT value FROM jsonb_array_elements(p->'requirements') LOOP
   IF item->>'status' IS DISTINCT FROM 'DRAFT' THEN RAISE EXCEPTION 'DRAFT_ONLY'; END IF;
   INSERT INTO public.requirements(id,project_id,requirement_key,title,description,status,row_version)
   VALUES((item->>'id')::uuid,project_uuid,item->>'key',item->>'title',item->>'description','DRAFT',0);
   FOR link IN SELECT value FROM jsonb_array_elements(item->'links') LOOP
     INSERT INTO public.requirement_sources(requirement_id,revision_id,source_locator,document_id,project_id)
     VALUES((item->>'id')::uuid,(link->>'revision_id')::uuid,link->>'source_locator',
       (link->>'document_id')::uuid,(link->>'project_id')::uuid);
   END LOOP;
   INSERT INTO d5_import.projection_intents VALUES(project_uuid,proposal_uuid,(item->>'id')::uuid,
     'BLOCKED_REVIEW',item->'plane_candidate');
 END LOOP;
 IF (SELECT count(*) FROM public.source_documents)<>3
    OR (SELECT count(*) FROM public.source_revisions)<>3
    OR (SELECT count(*) FROM public.requirements)<>6
    OR (SELECT count(*) FROM public.requirement_sources)<>7
    OR (SELECT count(*) FROM d5_import.projection_intents WHERE project_id=project_uuid AND proposal_id=proposal_uuid)<>6 THEN
   RAISE EXCEPTION 'IMPORTED_CARDINALITY_MISMATCH';
 END IF;
 INSERT INTO d5_import.receipts VALUES(project_uuid,proposal_uuid,request.plan_sha256,p->>'candidate_sha256',
   jsonb_build_object('status','DRAFT_IMPORTED_NOT_ADMITTED','project_id',project_uuid,'proposal_id',proposal_uuid,
   'plan_sha256',request.plan_sha256,'sources',3,'requirements',6,'source_links',
   (SELECT count(*) FROM public.requirement_sources),'projection_intents',6,
   'write_permitted',false,'D5_closed',false));
END;
$import$;
SELECT receipt FROM d5_import.receipts WHERE project_id=(:'plan'::jsonb->'project'->>'id')::uuid
 AND proposal_id=(:'plan'::jsonb->>'proposal_id')::uuid;
COMMIT;
