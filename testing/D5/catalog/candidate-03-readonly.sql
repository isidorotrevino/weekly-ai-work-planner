-- I395: prepared inspection, NOT a migration or an admission decision.
-- psql -X; supply d2_schema (identifier) and inspection_json (JSON literal).
-- Keep inputs/output private. No default database/schema, no automatic connection.
\set ON_ERROR_STOP on
\pset pager off
BEGIN TRANSACTION ISOLATION LEVEL REPEATABLE READ READ ONLY;
SET LOCAL statement_timeout = '15s';
SET LOCAL lock_timeout = '2s';
SELECT current_database() AS database_name, current_user AS reader,
       current_schema() AS default_schema, version() AS server_version,
       transaction_timestamp() AS snapshot_time,
       current_setting('transaction_read_only') AS read_only,
       current_setting('transaction_isolation') AS isolation;

-- Missing objects, RLS, views or insufficient privileges preclude absence claims.
WITH expected(name) AS (VALUES ('projects'), ('source_documents'),
 ('source_revisions'), ('requirements'), ('requirement_sources'), ('external_bindings'))
SELECT e.name, n.nspname, c.relkind, c.relrowsecurity, c.relforcerowsecurity,
       has_table_privilege(c.oid, 'SELECT') AS reader_can_select
FROM expected e
LEFT JOIN pg_namespace n ON n.nspname = :'d2_schema'
LEFT JOIN pg_class c ON c.relnamespace = n.oid AND c.relname = e.name
ORDER BY e.name;
SELECT c.relname, a.attname, format_type(a.atttypid,a.atttypmod) AS type,
       a.attnotnull
FROM pg_attribute a JOIN pg_class c ON c.oid=a.attrelid
JOIN pg_namespace n ON n.oid=c.relnamespace
WHERE n.nspname=:'d2_schema' AND c.relname IN
 ('projects','source_documents','source_revisions','requirements',
  'requirement_sources','external_bindings') AND a.attnum>0 AND NOT a.attisdropped
ORDER BY c.relname,a.attnum;
SELECT c.relname, k.conname, k.contype, k.convalidated,
       pg_get_constraintdef(k.oid) AS definition
FROM pg_constraint k JOIN pg_class c ON c.oid=k.conrelid
JOIN pg_namespace n ON n.oid=c.relnamespace
WHERE n.nspname=:'d2_schema' AND c.relname IN
 ('projects','source_documents','source_revisions','requirements',
  'requirement_sources','external_bindings') ORDER BY c.relname,k.conname;
SELECT c.relname, i.indisunique, i.indisvalid, pg_get_indexdef(i.indexrelid)
FROM pg_index i JOIN pg_class c ON c.oid=i.indrelid
JOIN pg_namespace n ON n.oid=c.relnamespace
WHERE n.nspname=:'d2_schema' AND c.relname IN
 ('projects','source_documents','source_revisions','requirements',
  'requirement_sources','external_bindings') ORDER BY c.relname,i.indexrelid;

-- CREATE_ONLY: any returned row requires conflict/identity review, never adoption.
WITH p AS (SELECT :'inspection_json'::jsonb AS j)
SELECT r.id, r.code, r.workflow_type, r.status, r.row_version
FROM :"d2_schema".projects r, p
WHERE r.id=(j->'project'->>'id')::uuid OR r.code=j->'project'->>'code';

-- Search globally, without limiting to the proposed project.
-- File-ID substring is a conservative alias lead, NOT URL canonicalization proof.
WITH wanted AS (
 SELECT * FROM jsonb_to_recordset(:'inspection_json'::jsonb->'sources') AS x
 (label text, document_id uuid, revision_id uuid, source_type text,
  source_uri text, file_id text, capture_sha256 text))
SELECT w.label, d.id, d.project_id, d.source_type, d.source_uri,
       d.current_revision_id,
       d.id=w.document_id AS id_match,
       d.source_type=w.source_type AND d.source_uri=w.source_uri AS exact_uri_match,
       position(w.file_id IN d.source_uri)>0 AS file_id_lead
FROM wanted w JOIN :"d2_schema".source_documents d ON
 d.id=w.document_id OR (d.source_type=w.source_type AND d.source_uri=w.source_uri)
 OR position(w.file_id IN d.source_uri)>0 ORDER BY w.label,d.id;
WITH wanted AS (
 SELECT * FROM jsonb_to_recordset(:'inspection_json'::jsonb->'sources') AS x
 (label text, document_id uuid, revision_id uuid, source_type text,
  source_uri text, file_id text, capture_sha256 text))
SELECT w.label, r.id, r.document_id, d.project_id, r.sha256, r.content_ref,
       r.external_revision
FROM wanted w JOIN :"d2_schema".source_revisions r ON
 r.id=w.revision_id OR r.document_id=w.document_id
 OR r.sha256=w.capture_sha256
LEFT JOIN :"d2_schema".source_documents d ON d.id=r.document_id
ORDER BY w.label,r.id;
WITH wanted AS (
 SELECT * FROM jsonb_to_recordset(:'inspection_json'::jsonb->'requirements') AS x
 (entry_ref text, id uuid, project_id uuid, requirement_key text))
SELECT w.entry_ref, r.id, r.project_id, r.requirement_key, r.status, r.row_version
FROM wanted w JOIN :"d2_schema".requirements r ON
 r.id=w.id OR (r.project_id=w.project_id AND r.requirement_key=w.requirement_key)
ORDER BY w.entry_ref,r.id;
-- Baseline-compatible join; V7 composite FK presence is checked above separately.
WITH wanted AS (
 SELECT * FROM jsonb_to_recordset(:'inspection_json'::jsonb->'requirements') AS x
 (entry_ref text, id uuid, project_id uuid, requirement_key text))
SELECT w.entry_ref, s.requirement_id, r.project_id AS requirement_project,
       s.revision_id, v.document_id, d.project_id AS document_project, s.source_locator
FROM wanted w JOIN :"d2_schema".requirements r ON
 r.id=w.id OR (r.project_id=w.project_id AND r.requirement_key=w.requirement_key)
JOIN :"d2_schema".requirement_sources s ON s.requirement_id=r.id
JOIN :"d2_schema".source_revisions v ON v.id=s.revision_id
JOIN :"d2_schema".source_documents d ON d.id=v.document_id
ORDER BY w.entry_ref,s.revision_id,s.source_locator;
-- No current-state approval/locking claim: later apply must recheck atomically.
ROLLBACK;
