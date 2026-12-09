-- SPDX-License-Identifier: GPL-3.0-only
-- Catalog-only inspection; keep raw results private. Never queries business rows.
BEGIN TRANSACTION READ ONLY;
SELECT json_build_object(
 'server_version', current_setting('server_version'),
 'transaction_read_only', current_setting('transaction_read_only'),
 'columns', (SELECT json_agg(x ORDER BY x.table_name,x.position) FROM (
  SELECT c.relname table_name,a.attnum position,a.attname column_name,
   format_type(a.atttypid,a.atttypmod) column_type,a.attnotnull not_null,
   pg_get_expr(d.adbin,d.adrelid) default_expression
  FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace
  JOIN pg_attribute a ON a.attrelid=c.oid
  LEFT JOIN pg_attrdef d ON d.adrelid=c.oid AND d.adnum=a.attnum
  WHERE n.nspname='public' AND c.relname IN ('issues','issue_labels','issue_assignees','states','projects') AND a.attnum>0 AND NOT a.attisdropped
 ) x),
 'constraints', (SELECT json_agg(x ORDER BY x.table_name,x.name) FROM (
  SELECT c.relname table_name,k.conname name,k.contype kind,k.convalidated validated,
   k.condeferrable deferrable,k.condeferred initially_deferred,pg_get_constraintdef(k.oid,true) definition
  FROM pg_constraint k JOIN pg_class c ON c.oid=k.conrelid JOIN pg_namespace n ON n.oid=c.relnamespace
  WHERE n.nspname='public' AND (c.relname IN ('issues','issue_labels','issue_assignees','states','projects') OR k.confrelid=to_regclass('public.issues'))
 ) x),
 'indexes', (SELECT json_agg(x ORDER BY x.table_name,x.name) FROM (
  SELECT c.relname table_name,ic.relname name,i.indisunique is_unique,i.indisvalid is_valid,
   pg_get_indexdef(i.indexrelid) definition
  FROM pg_index i JOIN pg_class c ON c.oid=i.indrelid JOIN pg_namespace n ON n.oid=c.relnamespace JOIN pg_class ic ON ic.oid=i.indexrelid
  WHERE n.nspname='public' AND c.relname IN ('issues','issue_labels','issue_assignees','states','projects')
 ) x),
 'triggers', (SELECT json_agg(x ORDER BY x.table_name,x.name) FROM (
  SELECT c.relname table_name,t.tgname name,t.tgenabled enabled,pg_get_triggerdef(t.oid,true) definition
  FROM pg_trigger t JOIN pg_class c ON c.oid=t.tgrelid JOIN pg_namespace n ON n.oid=c.relnamespace
  WHERE n.nspname='public' AND c.relname IN ('issues','issue_labels','issue_assignees','states','projects') AND NOT t.tgisinternal
 ) x),
 'ownership', (SELECT json_agg(x ORDER BY x.table_name) FROM (
  SELECT c.relname table_name,pg_get_userbyid(c.relowner) owner,c.relrowsecurity rls
  FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace
  WHERE n.nspname='public' AND c.relname IN ('issues','issue_labels','issue_assignees','states','projects')
 ) x),
 'application_role', (SELECT row_to_json(x) FROM (
  SELECT rolname,rolsuper,rolcreaterole,rolcreatedb,rolreplication,rolbypassrls FROM pg_roles WHERE rolname='plane'
 ) x)
);
ROLLBACK;
