#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Manage only the explicitly named D5 integration database; never other stacks."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import secrets
import subprocess

ROOT = Path(__file__).resolve().parents[2]
STATE = ROOT / 'work/d5-integration'
COMPOSE = Path(__file__).with_name('compose.yaml')
PROJECT = 'wap-d5-integration'


def compose(*args, input=None, timeout=180):
    env = dict(os.environ, D5_PASSWORD_FILE=str(STATE / 'database-password.secret'))
    return subprocess.run(['docker', 'compose', '--project-name', PROJECT,
                           '--file', str(COMPOSE), *args], env=env, input=input,
                          text=True, capture_output=True, timeout=timeout, check=True).stdout


def sql(statement):
    return compose('exec', '-T', 'db', 'psql', '-X', '-qAt', '-U', 'd5_owner',
                   '-d', 'planner_d5', '-v', 'ON_ERROR_STOP=1', input=statement)


def migrations():
    paths = [*ROOT.glob('migrations/V*__*.sql'),
             *ROOT.glob('migrations-proposed/V*__*.sql')]
    paths.sort(key=lambda p: int(p.name.split('__')[0][1:]))
    if [int(p.name.split('__')[0][1:]) for p in paths] != list(range(1, 12)):
        raise ValueError('EXPECTED_EXACTLY_D2_V1_TO_V11')
    return paths


def migration_identity():
    return [{'version': i, 'file': p.name,
             'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}
            for i, p in enumerate(migrations(), 1)]


def initialize():
    identity = migration_identity()
    exists = sql("SELECT to_regclass('d5_setup.migration_history') IS NOT NULL;").strip()
    if exists == 't':
        installed = json.loads(sql('SELECT json_agg(x ORDER BY version) FROM d5_setup.migration_history x;'))
        if installed != identity:
            raise ValueError('EXISTING_SCHEMA_MIGRATION_HASH_MISMATCH')
        return 'EXISTING_SCHEMA_HASHES_VERIFIED'
    if sql("SELECT count(*) FROM pg_tables WHERE schemaname NOT IN ('pg_catalog','information_schema');").strip() != '0':
        raise ValueError('REFUSE_TO_INITIALIZE_NONEMPTY_UNRECOGNIZED_DATABASE')
    # Atomic on the new database only; no fixtures, quotas, projects or imports.
    script = 'BEGIN;\n' + '\n'.join(p.read_text() for p in migrations())
    script += '''
CREATE SCHEMA d5_setup;
REVOKE ALL ON SCHEMA d5_setup FROM PUBLIC;
CREATE TABLE d5_setup.migration_history (version integer PRIMARY KEY, file text NOT NULL, sha256 text NOT NULL);
CREATE ROLE d5_catalog_reader NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOBYPASSRLS;
GRANT USAGE ON SCHEMA public TO d5_catalog_reader;
GRANT SELECT ON public.projects, public.source_documents, public.source_revisions,
 public.requirements, public.requirement_sources, public.external_bindings TO d5_catalog_reader;
'''
    for row in identity:
        # Filenames and hashes are derived from the fixed repository list.
        values = ','.join("'" + str(row[k]).replace("'", "''") + "'" for k in ('version', 'file', 'sha256'))
        script += 'INSERT INTO d5_setup.migration_history VALUES (' + values + ');\n'
    script += 'COMMIT;\n'
    sql(script)
    return 'D2_V1_TO_V11_INITIALIZED_WITHOUT_FIXTURES'


def up():
    STATE.mkdir(parents=True, exist_ok=True, mode=0o700)
    STATE.chmod(0o700)
    password = STATE / 'database-password.secret'
    if not password.exists():
        descriptor = os.open(password, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(descriptor, 'w') as stream:
            stream.write(secrets.token_urlsafe(48) + '\n')
    if not password.is_file() or password.is_symlink() or password.stat().st_mode & 0o077:
        raise ValueError('PRIVATE_REGULAR_PASSWORD_FILE_REQUIRED')
    compose('up', '--detach', '--wait', '--wait-timeout', '60', 'db')
    result = initialize()
    print(json.dumps({'database': 'planner_d5', 'schema': 'public', 'initialization': result,
                      'host_ports': [], 'network': 'none', 'provider_quota_changes': False}))


def inspect(inputs, output):
    if not output.parent.is_dir() or output.exists():
        raise ValueError('OUTPUT_REQUIRES_EXISTING_PRIVATE_DIRECTORY_AND_NEW_FILE')
    if output.parent.stat().st_mode & 0o077:
        raise ValueError('PRIVATE_OUTPUT_DIRECTORY_REQUIRED')
    data = json.loads(inputs.read_text())
    if len(data.get('sources', [])) != 3 or len(data.get('requirements', [])) != 6:
        raise ValueError('EXPECTED_REVIEWED_THREE_SOURCES_AND_SIX_REQUIREMENTS')
    # psql variable quoting must escape backslashes before apostrophes.
    value = json.dumps(data, ensure_ascii=True).replace('\\', '\\\\').replace("'", "\\'")
    query = "\\set inspection_json '" + value + "'\n\\set d2_schema public\n"
    query += 'SET ROLE d5_catalog_reader;\n'
    query += (ROOT / 'testing/D5/catalog/candidate-03-readonly.sql').read_text()
    result = sql(query)
    descriptor = os.open(output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(descriptor, 'w') as stream:
        stream.write(result)
    print(json.dumps({'catalog_read': 'COMPLETED_REQUIRES_REVIEW', 'admitted': False}))


def verify():
    tables = ('projects', 'source_documents', 'source_revisions', 'requirements',
              'requirement_sources', 'external_bindings')
    counts = ','.join("'" + name + "',(SELECT count(*) FROM public." + name + ')' for name in tables)
    query = "BEGIN READ ONLY; SET LOCAL ROLE d5_catalog_reader; SELECT json_build_object("
    query += "'reader',current_user,'read_only',current_setting('transaction_read_only'),'counts',json_build_object(" + counts + "),"
    query += """'visibility',(SELECT json_agg(json_build_object('name',relname,'kind',relkind,
 'rls',relrowsecurity,'force_rls',relforcerowsecurity,'select',has_table_privilege(c.oid,'SELECT')) ORDER BY relname)
 FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname='public'
 AND relname IN ('projects','source_documents','source_revisions','requirements','requirement_sources','external_bindings')),
 'constraints',(SELECT json_agg(json_build_object('name',conname,'valid',convalidated,'definition',pg_get_constraintdef(k.oid)) ORDER BY conname)
 FROM pg_constraint k JOIN pg_class c ON c.oid=k.conrelid JOIN pg_namespace n ON n.oid=c.relnamespace
 WHERE n.nspname='public' AND conname IN ('fk_req_source_document_project','fk_req_source_requirement_project',
 'fk_req_source_revision_document','uq_external_namespace','uq_internal_namespace','source_documents_source_type_source_uri_key'))); ROLLBACK;"""
    result = json.loads(sql(query))
    if (result['reader'] != 'd5_catalog_reader' or result['read_only'] != 'on'
            or len(result['visibility']) != 6 or not all(t['kind'] == 'r' and t['select']
            and not t['rls'] and not t['force_rls'] for t in result['visibility'])
            or len(result['constraints']) != 6 or not all(c['valid'] for c in result['constraints'])):
        raise ValueError('CATALOG_REQUIRES_VISIBILITY_OR_CONSTRAINT_REVIEW')
    # Negative permission test; failure aborts and connection exit rolls back.
    try:
        sql("BEGIN; SET LOCAL ROLE d5_catalog_reader; INSERT INTO public.projects(code,name,workflow_type) VALUES ('DENIED','DENIED','DRIVE_PLANE'); ROLLBACK;")
    except subprocess.CalledProcessError as error:
        if 'permission denied' not in error.stderr:
            raise ValueError('UNEXPECTED_PERMISSION_TEST_FAILURE') from error
    else:
        raise ValueError('READER_WRITE_WAS_NOT_DENIED')
    result['reader_write_denied'] = True
    result['business_counts'] = json.loads(sql("""BEGIN READ ONLY; SELECT json_build_object(
 'resources',(SELECT count(*) FROM public.resources),'capacity_accounts',(SELECT count(*) FROM d2.accounts),
 'operations',(SELECT count(*) FROM public.operations),'tasks',(SELECT count(*) FROM public.tasks)); ROLLBACK;"""))
    result['admitted'] = False
    print(json.dumps(result, sort_keys=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('up')
    commands.add_parser('status')
    commands.add_parser('verify')
    inspection = commands.add_parser('inspect')
    inspection.add_argument('--inputs', type=Path, required=True)
    inspection.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == 'up': up()
        elif args.command == 'status': print(compose('ps', '--format', 'json'))
        elif args.command == 'verify': verify()
        else: inspect(args.inputs, args.output)
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        # SQL/client errors can contain private values; don't echo their output.
        parser.exit(1, type(error).__name__ + ': database action failed; no admission\n')


if __name__ == '__main__':
    main()
