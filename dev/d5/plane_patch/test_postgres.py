# SPDX-License-Identifier: GPL-3.0-only
"""Disposable PostgreSQL tests; never connects to configured Plane or D2.

Choose local PCC407_PG_IMAGE or PCC407_PG_BIN (initdb/pg_ctl).
PCC407_PG_SHARE and PCC407_PSQL are optional; psql otherwise comes from PATH.
The fixture models the inspected columns/FK shape, not all Plane migrations.
"""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import subprocess
import shutil
import tempfile
import threading
import time
import unittest
from uuid import uuid4

W = '00000000-0000-4000-8000-000000000001'
P = '00000000-0000-4000-8000-000000000002'
PATCH = Path(__file__).with_name('001_concurrency.sql')


def uid():
    return str(uuid4())


class PostgreSQLPatch(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        value = os.environ.get('PCC407_PG_BIN')
        image = os.environ.get('PCC407_PG_IMAGE')
        if bool(value) == bool(image):
            raise unittest.SkipTest('Choose exactly one PCC407_PG_BIN or PCC407_PG_IMAGE; no existing DB fallback')
        cls.bin = Path(value) if value else None
        cls.container_id = None
        cls.temp = tempfile.TemporaryDirectory(prefix='pcc407-isolated-')
        cls.root = Path(cls.temp.name)
        cls.data = cls.root/'data'
        cls.socket = cls.root/'socket'
        cls.socket.mkdir(mode=0o700)
        cls.started = False
        try:
            if image:
                cls.socket.chmod(0o1777)  # parent is private; container UID can create its socket
                command = ['docker', 'run', '--detach', '--pull=never',
                           '--network', 'none', '--name', 'pcc407-test-'+uid(),
                           '--label', 'wap.fixture=pcc407', '--tmpfs', '/var/lib/postgresql/data',
                           '--mount', 'type=bind,src='+str(cls.socket)+',dst=/socket',
                           '-e', 'POSTGRES_USER=fixture_admin',
                           '-e', 'POSTGRES_HOST_AUTH_METHOD=trust', image,
                           '-c', 'listen_addresses=', '-c', 'unix_socket_directories=/var/run/postgresql,/socket']
                run = subprocess.run(command, check=True, capture_output=True, text=True, timeout=30)
                cls.container_id = run.stdout.strip()
                if len(cls.container_id) != 64 or any(c not in '0123456789abcdef' for c in cls.container_id):
                    raise RuntimeError('Unexpected fixture container ID')
                deadline = time.monotonic()+30
                while time.monotonic()<deadline:
                    logs = subprocess.run(['docker', 'logs', cls.container_id], capture_output=True,
                                          text=True, check=True, timeout=5)
                    if 'PostgreSQL init process complete' in logs.stdout+logs.stderr:
                        try:
                            cls.sql('SELECT 1;')
                            break
                        except AssertionError:
                            pass
                    state = subprocess.run(['docker', 'inspect', '--format', '{{.State.Status}}',
                                            cls.container_id], capture_output=True, text=True, timeout=5)
                    if state.stdout.strip() == 'exited':
                        raise RuntimeError(logs.stdout+logs.stderr)
                    time.sleep(0.1)
                else:
                    raise RuntimeError('Fixture did not become ready')
            else:
                init = [str(cls.bin/'initdb'), '-D', str(cls.data), '--username=fixture_admin',
                        '--auth-local=trust', '--auth-host=reject', '--encoding=UTF8',
                        '--locale=C', '--no-sync']
                if os.environ.get('PCC407_PG_SHARE'):
                    init += ['-L', os.environ['PCC407_PG_SHARE']]
                subprocess.run(init, check=True, capture_output=True, timeout=30)
                options = '-F -k '+str(cls.socket)+" -c listen_addresses=''"
                started = subprocess.run([str(cls.bin/'pg_ctl'), '-D', str(cls.data), '-l',
                                          str(cls.root/'server.log'), '-o', options, '-w', 'start'],
                                         check=False, capture_output=True, timeout=30)
                if started.returncode:
                    raise RuntimeError((cls.root/'server.log').read_text())
                cls.started = True
            cls.sql('''CREATE ROLE plane LOGIN;
CREATE TABLE public.issues (
 id uuid PRIMARY KEY, workspace_id uuid NOT NULL, project_id uuid NOT NULL,
 name varchar(255) NOT NULL, external_source varchar(255),external_id varchar(255),
 updated_at timestamptz NOT NULL DEFAULT now(),deleted_at timestamptz,
 parent_id uuid REFERENCES public.issues(id) DEFERRABLE INITIALLY DEFERRED);
CREATE TABLE public.issue_labels (
 id uuid PRIMARY KEY, issue_id uuid REFERENCES public.issues(id) DEFERRABLE INITIALLY DEFERRED,
 label_id uuid NOT NULL);
CREATE TABLE public.issue_relations (
 id uuid PRIMARY KEY, issue_id uuid REFERENCES public.issues(id) DEFERRABLE INITIALLY DEFERRED,
 related_issue_id uuid REFERENCES public.issues(id) DEFERRABLE INITIALLY DEFERRED);
ALTER TABLE public.issues OWNER TO plane;
ALTER TABLE public.issue_labels OWNER TO plane;
ALTER TABLE public.issue_relations OWNER TO plane;
''')
            cls.sql(PATCH.read_text())
            cls.version = cls.sql('SHOW server_version;').strip()
            print('Fixture PostgreSQL version:', cls.version)
        except BaseException:
            cls.tearDownClass()
            raise

    @classmethod
    def tearDownClass(cls):
        if getattr(cls, 'container_id', None):
            subprocess.run(['docker', 'rm', '-f', cls.container_id], check=True,
                           capture_output=True, timeout=30)
            cls.container_id = None
        if getattr(cls, 'started', False):
            subprocess.run([str(cls.bin/'pg_ctl'), '-D', str(cls.data), '-m', 'immediate',
                            '-w', 'stop'], check=True, capture_output=True, timeout=30)
            cls.started = False
        if hasattr(cls, 'temp'):
            cls.temp.cleanup()

    @classmethod
    def sql(cls, text, fail=False, user='fixture_admin'):
        command = [os.environ.get('PCC407_PSQL') or shutil.which('psql'), '-h', str(cls.socket), '-U', user,
                   '-d', 'postgres', '-X', '-qAt', '-v', 'ON_ERROR_STOP=1']
        result = subprocess.run(command, input=text, text=True, capture_output=True, timeout=15)
        if fail:
            if result.returncode == 0:
                raise AssertionError('Expected rejection')
            return result.stderr
        if result.returncode:
            raise AssertionError(result.stderr)
        return result.stdout.strip()

    def begin(self, op, request='same'):
        return f"BEGIN; SET LOCAL ROLE pcc407_owner; SELECT pcc407.reserve_operation('{W}','{P}','{op}',convert_to('{request}','UTF8'));\n"

    def identity(self, op, rid, key):
        return f"SELECT pcc407.reserve_identity('{W}','{P}','{op}','fixture','{key}','{rid}');\n"

    def insert(self, rid, key):
        return f"INSERT INTO public.issues(id,workspace_id,project_id,name,external_source,external_id) VALUES('{rid}','{W}','{P}','Synthetic','fixture','{key}');\n"

    def finish(self, op, status=200):
        return f"SELECT pcc407.finish_operation('{W}','{P}','{op}',{status},'{{}}'); COMMIT;"

    def created(self):
        op, rid, key = uid(), uid(), uid()
        self.sql(self.begin(op)+self.identity(op, rid, key)+self.insert(rid, key)+self.finish(op, 201))
        return op, rid, key

    def lock(self, op, rid, revision):
        return f"SELECT pcc407.lock_revision('{W}','{P}','{op}','{rid}',{revision});\n"

    def test_preflight_rejects_all_partial_or_empty_identity_shapes(self):
        preflight = 'DO $$ BEGIN'+PATCH.read_text().split('DO $$ BEGIN', 1)[1].split('END $$;', 1)[0]+'END $$;'
        variants = [(None,None,False),(None,'',True),('',None,True),('', '',True),
                    ('fixture',None,True),(None,'key',True),('fixture','',True),('', 'key',True)]
        for source, key, reject in variants:
            with self.subTest(source=source, key=key):
                rid = uid()
                values = ["NULL" if v is None else "'"+v+"'" for v in (source,key)]
                # Privileged fixture seeding models legacy data before the migration.
                self.sql("SET session_replication_role=replica;"+
                         f"INSERT INTO issues(id,workspace_id,project_id,name,external_source,external_id) VALUES('{rid}','{W}','{P}','Legacy',{values[0]},{values[1]});")
                try:
                    self.sql(preflight, fail=reject)
                finally:
                    self.sql(f"SET session_replication_role=replica; DELETE FROM issues WHERE id='{rid}';")

    def test_preflight_refuses_privileged_application_membership(self):
        preflight = 'DO $$ BEGIN'+PATCH.read_text().split('DO $$ BEGIN', 1)[1].split('END $$;', 1)[0]+'END $$;'
        self.sql('CREATE ROLE fixture_escalation NOLOGIN CREATEROLE; GRANT fixture_escalation TO plane;')
        try:
            self.sql(preflight, fail=True)
        finally:
            self.sql('REVOKE fixture_escalation FROM plane; DROP ROLE fixture_escalation;')

    def test_role_boundary_and_legacy_protected_write(self):
        _, rid, _ = self.created()
        for statement in [f"UPDATE public.issues SET name='stale' WHERE id='{rid}';",
                          f"DELETE FROM public.issues WHERE id='{rid}';",
                          'ALTER TABLE public.issues DISABLE TRIGGER pcc407_issue_guard;',
                          'SET ROLE pcc407_owner;', 'DROP SCHEMA public CASCADE;',
                          "INSERT INTO pcc407.operations VALUES(NULL,NULL,NULL,NULL,NULL,NULL,NULL);"]:
            self.sql(statement, fail=True, user='plane')
        self.assertEqual(self.sql(f"SELECT name FROM issues WHERE id='{rid}';"), 'Synthetic')

    def test_unprotected_writes_still_work_and_revision_is_managed(self):
        rid = uid()
        self.sql(f"SET ROLE plane; INSERT INTO issues(id,workspace_id,project_id,name) VALUES('{rid}','{W}','{P}','Unprotected'); UPDATE issues SET name='Edited' WHERE id='{rid}';")
        self.assertEqual(self.sql(f"SELECT pcc407_revision FROM issues WHERE id='{rid}';"), '2')
        self.sql(f"SET ROLE plane; UPDATE issues SET pcc407_revision=1 WHERE id='{rid}';", fail=True)

    def test_receipt_replay_alias_and_terminal_rejection(self):
        original, rid, key = self.created()
        replay = self.sql(self.begin(original)+"COMMIT;")
        self.assertTrue(json.loads(replay)['historical'])
        alias = uid()
        self.sql(self.begin(alias)+self.identity(alias, uid(), key)+'COMMIT;')
        self.assertEqual(self.sql(f"SELECT result->>'remote_id' FROM pcc407.operations WHERE operation_id='{alias}';"), rid)
        conflict = self.sql(self.begin(original, 'different')+'COMMIT;')
        self.assertEqual(json.loads(conflict)['status'], 409)
        rejected = uid()
        self.sql(self.begin(rejected)+self.finish(rejected, 400))
        self.assertEqual(json.loads(self.sql(self.begin(rejected)+'COMMIT;'))['status'], 400)

    def test_no_pending_receipt_or_effect_can_commit(self):
        op, rid, key = uid(), uid(), uid()
        self.sql(self.begin(op)+self.identity(op, rid, key)+self.insert(rid, key)+'COMMIT;', fail=True)
        self.assertEqual(self.sql(f"SELECT count(*) FROM issues WHERE id='{rid}';"), '0')
        self.assertEqual(self.sql(f"SELECT count(*) FROM pcc407.identities WHERE remote_id='{rid}';"), '0')
        self.assertEqual(self.sql(f"SELECT count(*) FROM pcc407.operations WHERE operation_id='{op}';"), '0')

    def test_revision_and_relation_share_one_operation_and_outbox(self):
        _, rid, _ = self.created()
        op = uid()
        self.sql(self.begin(op)+self.lock(op, rid, 1)+
                 f"UPDATE issues SET name='First' WHERE id='{rid}'; UPDATE issues SET name='Second' WHERE id='{rid}'; INSERT INTO issue_labels VALUES('{uid()}','{rid}','{uid()}');\n"+self.finish(op))
        self.assertEqual(self.sql(f"SELECT pcc407_revision FROM issues WHERE id='{rid}';"), '2')
        self.assertEqual(self.sql(f"SELECT count(*) FROM pcc407.outbox WHERE operation_id='{op}';"), '1')
        self.sql(f"SET ROLE plane; INSERT INTO issue_labels VALUES('{uid()}','{rid}','{uid()}');", fail=True)
        stale = uid()
        self.sql(self.begin(stale)+self.lock(stale, rid, 1)+'COMMIT;')
        self.assertEqual(self.sql(f"SELECT status FROM pcc407.operations WHERE operation_id='{stale}';"), '412')

    def race_creates(self, requests, expected_statuses):
        key = uid()
        barrier = threading.Barrier(2)
        def writer(number):
            op, rid = uid(), uid()
            # Decide whether native CREATE is needed from the reservation's result.
            script = self.begin(op, requests[number])+self.identity(op, rid, key)
            script += f"SELECT EXISTS(SELECT 1 FROM pcc407.contexts WHERE transaction_id=pg_current_xact_id() AND remote_id='{rid}') AS winner \\gset\n\\if :winner\n"
            script += self.insert(rid, key)+"SELECT pg_sleep(0.2);\n"+self.finish(op, 201)
            script += '\n\\else\nCOMMIT;\n\\endif\n'
            barrier.wait(timeout=5)
            self.sql(script)
            return op
        with ThreadPoolExecutor(max_workers=2) as pool:
            operations = list(pool.map(writer, [0, 1]))
        statuses = sorted(int(self.sql(f"SELECT status FROM pcc407.operations WHERE operation_id='{op}';")) for op in operations)
        self.assertEqual(statuses, expected_statuses)
        self.assertEqual(self.sql(f"SELECT count(*) FROM issues WHERE external_source='fixture' AND external_id='{key}';"), '1')

    def test_independent_creators_share_one_identity(self):
        self.race_creates(['same','same'], [200,201])

    def test_independent_conflicting_creates_never_overwrite(self):
        self.race_creates(['left','right'], [201,409])

    def test_independent_stale_updates_cannot_both_commit(self):
        _, rid, _ = self.created()
        barrier = threading.Barrier(2)
        def writer(_):
            op = uid()
            script = self.begin(op)+self.lock(op, rid, 1)
            script += f"SELECT EXISTS(SELECT 1 FROM pcc407.contexts WHERE transaction_id=pg_current_xact_id() AND remote_id='{rid}') AS winner \\gset\n\\if :winner\n"
            script += f"UPDATE issues SET name='{op}' WHERE id='{rid}'; SELECT pg_sleep(0.2);\n"+self.finish(op)
            script += '\n\\else\nCOMMIT;\n\\endif\n'
            barrier.wait(timeout=5)
            self.sql(script)
            return op
        with ThreadPoolExecutor(max_workers=2) as pool:
            operations = list(pool.map(writer, [0, 1]))
        statuses = sorted(int(self.sql(f"SELECT status FROM pcc407.operations WHERE operation_id='{op}';")) for op in operations)
        self.assertEqual(statuses, [200, 412])

    def test_parent_pointer_cannot_bypass_protected_root(self):
        _, parent, _ = self.created()
        child = uid()
        self.sql(f"INSERT INTO issues(id,workspace_id,project_id,name) VALUES('{child}','{W}','{P}','Child');")
        self.sql(f"UPDATE issues SET parent_id='{parent}' WHERE id='{child}';", fail=True, user='plane')
        self.assertEqual(self.sql(f"SELECT pcc407_revision FROM issues WHERE id='{parent}';"), '1')

    def test_closed_context_cannot_authorize_another_write(self):
        _, rid, _ = self.created()
        op = uid()
        script = self.begin(op)+self.lock(op, rid, 1)
        script += f"UPDATE issues SET name='First' WHERE id='{rid}';"
        script += self.finish(op).replace(' COMMIT;', '')
        script += f"UPDATE issues SET name='Late' WHERE id='{rid}'; COMMIT;"
        self.sql(script, fail=True)
        self.assertEqual(self.sql(f"SELECT name FROM issues WHERE id='{rid}';"), 'Synthetic')
        self.assertEqual(self.sql(f"SELECT count(*) FROM pcc407.operations WHERE operation_id='{op}';"), '0')
        self.assertEqual(self.sql(f"SELECT count(*) FROM pcc407.outbox WHERE operation_id='{op}';"), '0')

    def test_tombstone_and_closed_operation_are_permanent(self):
        original, rid, key = self.created()
        op = uid()
        self.sql(self.begin(op)+self.lock(op, rid, 1)+f"UPDATE issues SET deleted_at=now() WHERE id='{rid}';\n"+self.finish(op))
        alias = uid()
        self.sql(self.begin(alias)+self.identity(alias, uid(), key)+'COMMIT;')
        self.assertEqual(self.sql(f"SELECT status FROM pcc407.operations WHERE operation_id='{alias}';"), '410')
        self.sql(f"SET ROLE pcc407_owner; DELETE FROM pcc407.identities WHERE remote_id='{rid}';", fail=True)
        self.sql(f"SET ROLE pcc407_owner; UPDATE pcc407.operations SET result='{{}}' WHERE operation_id='{original}';", fail=True)


if __name__ == '__main__':
    unittest.main()
