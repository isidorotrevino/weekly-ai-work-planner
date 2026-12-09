# SPDX-License-Identifier: GPL-3.0-only
"""Candidate-02 repairs, using the original isolated harness without changing it."""
from pathlib import Path
import os
import selectors
import shutil
import subprocess
from dev.d5.plane_patch import test_postgres as harness
from dev.d5.plane_patch import test_review_i413 as review


class Candidate02Tests(harness.PostgreSQLPatch):
    @classmethod
    def setUpClass(cls):
        cls.original_patch = harness.PATCH
        harness.PATCH = Path(__file__).with_name('candidate02_concurrency.sql')
        try:
            super().setUpClass()
            cls.fixture = cls()
        except BaseException:
            harness.PATCH = cls.original_patch
            raise

    @classmethod
    def tearDownClass(cls):
        try:
            super().tearDownClass()
        finally:
            harness.PATCH = cls.original_patch

    def test_role_boundary_and_legacy_protected_write(self):
        # Explicit privilege oracle: catches INSERT-only leaks even if a trigger's
        # SELECT later fails. Never infer authorization from a malformed row.
        self.assertEqual(self.sql("SELECT has_table_privilege(current_user,'pcc407.operations','INSERT');",
                                  user='plane'), 'f')
        super().test_role_boundary_and_legacy_protected_write()
        op = harness.uid()
        valid = f"INSERT INTO pcc407.operations(workspace_id,project_id,operation_id,request_bytes,status,result) VALUES('{harness.W}','{harness.P}','{op}',convert_to('positive-control','UTF8'),400,'{{}}');"
        error = self.sql('\\set VERBOSITY verbose\n'+valid, fail=True, user='plane')
        self.assertIn('42501', error)
        self.assertIn('operations', error)
        # Same payload commits for the authorized writer, proving field validity.
        self.sql('BEGIN; SET LOCAL ROLE pcc407_owner; '+valid+' COMMIT;')
        self.assertEqual(self.sql(f"SELECT status FROM pcc407.operations WHERE operation_id='{op}';"), '400')

    # Call the review properties normally, WITHOUT inheriting expectedFailure.
    # The original candidate and its historical counterexample tests stay intact.
    def test_R01_rejected_creation_does_not_adopt_legacy_or_foreign_resource(self):
        review.Candidate01Review.test_CE01_rejected_creation_must_not_persist_identity(self)

    def test_R02_unprotected_restore_works(self):
        review.Candidate01Review.test_CE02_ordinary_unprotected_restore_must_work(self)

    def test_R03_revised_oracle_kills_select_insert_mutant(self):
        review.Candidate01Review.test_CE03_original_privilege_oracle_must_detect_bad_grant(self)

    def test_R04_fresh_reservation_can_commit_rejection_without_orphan(self):
        op, rid, key = harness.uid(), harness.uid(), harness.uid()
        self.sql(self.begin(op, 'rejected')+self.identity(op, rid, key)+self.finish(op, 400))
        self.assertEqual(self.sql(f"SELECT status FROM pcc407.operations WHERE operation_id='{op}';"), '400')
        for table, field in [('issues','id'),('pcc407.identities','remote_id'),('pcc407.contexts','remote_id')]:
            self.assertEqual(self.sql(f"SELECT count(*) FROM {table} WHERE {field}='{rid}';"), '0')
        self.assertEqual(self.sql(f"SELECT count(*) FROM pcc407.outbox WHERE operation_id='{op}';"), '0')
        # The unclaimed key is available to a later genuinely successful creation.
        later, new_id = harness.uid(), harness.uid()
        self.sql(self.begin(later, 'valid')+self.identity(later, new_id, key)+
                 self.insert(new_id, key)+self.finish(later, 201))

    def seed_legacy(self):
        rid, key = harness.uid(), harness.uid()
        self.sql('SET session_replication_role=replica;'+self.insert(rid,key))
        return rid,key

    def assert_creation_rollback(self, op, rid):
        self.assertEqual(self.sql(f"SELECT count(*) FROM pcc407.identities WHERE remote_id='{rid}';"), '0')
        self.assertEqual(self.sql(f"SELECT count(*) FROM pcc407.operations WHERE operation_id='{op}';"), '0')
        self.assertEqual(self.sql(f"SELECT count(*) FROM pcc407.outbox WHERE operation_id='{op}';"), '0')
        self.assertEqual(self.sql(f"SELECT name FROM issues WHERE id='{rid}';"), 'Synthetic')

    def test_R05_update_is_not_insert_proof(self):
        rid,key = self.seed_legacy()
        op = harness.uid()
        script = self.begin(op)+self.identity(op,rid,key)
        script += f"UPDATE issues SET name='Not a creation' WHERE id='{rid}';"
        error = self.sql(script+self.finish(op,201), fail=True)
        self.assertIn('PCC407_CREATION_PROOF_REQUIRED',error)
        self.assert_creation_rollback(op,rid)

    def test_R06_on_conflict_do_nothing_is_not_insert_proof(self):
        rid,key = self.seed_legacy()
        op = harness.uid()
        attempted = self.insert(rid,key).strip().rstrip(';')+' ON CONFLICT DO NOTHING;'
        error = self.sql(self.begin(op)+self.identity(op,rid,key)+attempted+self.finish(op,201), fail=True)
        self.assertIn('PCC407_CREATION_PROOF_REQUIRED',error)
        self.assert_creation_rollback(op,rid)

    def test_R07_deferred_proof_rejects_alternate_bad_terminalization(self):
        rid,key = self.seed_legacy()
        op = harness.uid()
        script = self.begin(op)+self.identity(op,rid,key)
        script += f"UPDATE pcc407.operations SET status=400,result='{{}}' WHERE operation_id='{op}'; COMMIT;"
        error = self.sql(script,fail=True)
        self.assertIn('PCC407_IDENTITY_CREATION_REQUIRED',error)
        self.assert_creation_rollback(op,rid)

    def test_R08_oracle_detects_insert_only_mutant(self):
        self.sql('GRANT INSERT ON pcc407.operations TO plane;')
        try:
            with self.assertRaises(AssertionError):
                self.test_role_boundary_and_legacy_protected_write()
        finally:
            self.sql('REVOKE INSERT ON pcc407.operations FROM plane;')

    def test_R09_finalized_creation_context_cannot_be_erased(self):
        op,rid,_ = self.created()
        for statement in [f"DELETE FROM pcc407.contexts WHERE remote_id='{rid}';",
                          f"UPDATE pcc407.contexts SET inserted=false WHERE remote_id='{rid}';"]:
            error = self.sql('SET ROLE pcc407_owner; '+statement,fail=True)
            self.assertIn('PCC407_CONTEXT_CLOSED',error)

    def test_R10_restore_revision_and_protected_boundary(self):
        rid = harness.uid()
        self.sql(f"INSERT INTO issues(id,workspace_id,project_id,name) VALUES('{rid}','{harness.W}','{harness.P}','Ordinary'); UPDATE issues SET deleted_at=now() WHERE id='{rid}'; UPDATE issues SET deleted_at=NULL WHERE id='{rid}';",user='plane')
        self.assertEqual(self.sql(f"SELECT pcc407_revision FROM issues WHERE id='{rid}';"),'3')
        error = self.sql(f"UPDATE issues SET external_source='fixture',external_id='{harness.uid()}' WHERE id='{rid}';",fail=True,user='plane')
        self.assertIn('PCC407_PROTOCOL_REQUIRED',error)
        self.assertEqual(self.sql(f"SELECT external_source IS NULL AND external_id IS NULL FROM issues WHERE id='{rid}';"),'t')
        _,protected,_ = self.created()
        op = harness.uid()
        self.sql(self.begin(op)+self.lock(op,protected,1)+
                 f"UPDATE issues SET deleted_at=now() WHERE id='{protected}';"+self.finish(op))
        error = self.sql(f"SET ROLE pcc407_owner; UPDATE issues SET deleted_at=NULL WHERE id='{protected}';",fail=True)
        self.assertIn('PCC407_TOMBSTONE_PERMANENT',error)

    def test_R11_cancelled_claim_does_not_authorize_legacy_update(self):
        rid,key = self.seed_legacy()
        rejected = harness.uid()
        self.sql(self.begin(rejected)+self.identity(rejected,rid,key)+self.finish(rejected,400))
        update = harness.uid()
        self.sql(self.begin(update,'later-update')+self.lock(update,rid,1)+'COMMIT;')
        self.assertEqual(self.sql(f"SELECT status FROM pcc407.operations WHERE operation_id='{update}';"),'404')
        self.assertEqual(self.sql(f"SELECT name FROM issues WHERE id='{rid}';"),'Synthetic')
        self.assertEqual(self.sql(f"SELECT count(*) FROM pcc407.outbox WHERE operation_id='{update}';"),'0')

    def late_parent(self, protected, root_pointer=False):
        rid,key,child_id = harness.uid(),harness.uid(),harness.uid()
        if root_pointer:
            self.sql(f"INSERT INTO issues(id,workspace_id,project_id,name) VALUES('{child_id}','{harness.W}','{harness.P}','Ordinary child');",user='plane')
            change = f"UPDATE issues SET parent_id='{rid}' WHERE id='{child_id}'; UPDATE issues SET name='Updated child' WHERE id='{child_id}';"
        else:
            change = f"INSERT INTO issue_labels VALUES('{child_id}','{rid}','{harness.uid()}');"
        command = [os.environ.get('PCC407_PSQL') or shutil.which('psql'),
                   '-h',str(self.socket),'-U','plane','-d','postgres',
                   '-X','-qAt','-v','ON_ERROR_STOP=1']
        child = subprocess.Popen(command,stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE,text=True)
        try:
            child.stdin.write("BEGIN; "+change+" SELECT 'READY';\n")
            child.stdin.flush()
            with selectors.DefaultSelector() as selector:
                selector.register(child.stdout,selectors.EVENT_READ)
                self.assertTrue(selector.select(5),'child must reach the deferred-FK barrier')
                self.assertEqual(child.stdout.readline().strip(),'READY')
            if protected:
                op = harness.uid()
                self.sql(self.begin(op)+self.identity(op,rid,key)+self.insert(rid,key)+self.finish(op,201))
            else:
                self.sql(f"INSERT INTO issues(id,workspace_id,project_id,name) VALUES('{rid}','{harness.W}','{harness.P}','Ordinary');",user='plane')
            child.stdin.write('COMMIT;\n')
            child.stdin.close()
            child.stdin = None
            _,error = child.communicate(timeout=10)
            if protected:
                self.assertNotEqual(child.returncode,0,'late protected root must not accept legacy relation')
                self.assertIn('PCC407_DEFERRED_PROTOCOL_REQUIRED',error)
                if root_pointer:
                    self.assertEqual(self.sql(f"SELECT parent_id IS NULL FROM issues WHERE id='{child_id}';"),'t')
                else:
                    self.assertEqual(self.sql(f"SELECT count(*) FROM issue_labels WHERE id='{child_id}';"),'0')
            else:
                self.assertEqual(child.returncode,0,error)
                if root_pointer:
                    self.assertEqual(self.sql(f"SELECT parent_id::text FROM issues WHERE id='{child_id}';"),rid)
                else:
                    self.assertEqual(self.sql(f"SELECT count(*) FROM issue_labels WHERE id='{child_id}';"),'1')
        finally:
            if child.poll() is None:
                child.kill()
                child.communicate(timeout=5)
            if child.stdin is not None:
                child.stdin.close()

    def test_R12_deferred_FK_cannot_bypass_late_protected_root(self):
        for protected in (True,False):
            with self.subTest(protected=protected):
                self.late_parent(protected)

    def test_R13_authorized_child_before_parent_keeps_creation_atomic(self):
        op,rid,key,label = harness.uid(),harness.uid(),harness.uid(),harness.uid()
        script = self.begin(op)+self.identity(op,rid,key)
        script += f"INSERT INTO issue_labels VALUES('{label}','{rid}','{harness.uid()}');"
        self.sql(script+self.insert(rid,key)+self.finish(op,201))
        self.assertEqual(self.sql(f"SELECT count(*) FROM issue_labels WHERE id='{label}';"),'1')
        self.assertEqual(self.sql(f"SELECT pcc407_revision FROM issues WHERE id='{rid}';"),'1')
        self.assertEqual(self.sql(f"SELECT count(*) FROM pcc407.outbox WHERE operation_id='{op}';"),'1')

    def test_R14_deleted_pending_references_do_not_require_missing_parent(self):
        label,child = harness.uid(),harness.uid()
        self.sql(f"BEGIN; INSERT INTO issue_labels VALUES('{label}','{harness.uid()}','{harness.uid()}'); DELETE FROM issue_labels WHERE id='{label}'; INSERT INTO issues(id,workspace_id,project_id,name,parent_id) VALUES('{child}','{harness.W}','{harness.P}','Transient','{harness.uid()}'); DELETE FROM issues WHERE id='{child}'; COMMIT;",user='plane')

    def test_R15_parent_pointer_final_tuple_is_checked_after_unrelated_update(self):
        for protected in (True,False):
            with self.subTest(protected=protected):
                self.late_parent(protected,root_pointer=True)

    def test_R16_existing_update_context_cannot_run_insert_upsert(self):
        _,rid,key = self.created()
        op = harness.uid()
        attempted = self.insert(rid,key).strip().rstrip(';')+" ON CONFLICT(id) DO UPDATE SET name='Upsert';"
        error = self.sql(self.begin(op,'update')+self.lock(op,rid,1)+attempted+self.finish(op),fail=True)
        self.assertIn('PCC407_IDENTITY_RESERVATION_REQUIRED',error)
        self.assertEqual(self.sql(f"SELECT pcc407_revision FROM issues WHERE id='{rid}';"),'1')
        valid = harness.uid()
        self.sql(self.begin(valid,'update')+self.lock(valid,rid,1)+
                 f"UPDATE issues SET name='Valid update' WHERE id='{rid}';"+self.finish(valid))
        self.assertEqual(self.sql(f"SELECT pcc407_revision FROM issues WHERE id='{rid}';"),'2')


if __name__ == '__main__':
    import unittest
    unittest.main()
