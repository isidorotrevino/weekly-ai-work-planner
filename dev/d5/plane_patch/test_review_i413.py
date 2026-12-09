# SPDX-License-Identifier: GPL-3.0-only
"""I413 counterexamples, not admission tests or repairs to candidate 01.

Each expectedFailure states a property the candidate/test oracle should satisfy.
A repair must turn it into an unexpected success, then remove the marker after
review. Uses only the disposable local harness, never the private YAML or SSH.
"""
import json
import unittest
from dev.d5.plane_patch import test_postgres as harness


class Candidate01Review(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        harness.PostgreSQLPatch.setUpClass()
        cls.fixture = harness.PostgreSQLPatch()

    @classmethod
    def tearDownClass(cls):
        harness.PostgreSQLPatch.tearDownClass()

    @unittest.expectedFailure
    def test_CE01_rejected_creation_must_not_persist_identity(self):
        f = self.fixture
        observations = []
        for foreign_namespace in (False, True):
            rid, key, op = harness.uid(), harness.uid(), harness.uid()
            w = harness.uid() if foreign_namespace else harness.W
            p = harness.uid() if foreign_namespace else harness.P
            # Privileged fixture seed represents data present BEFORE installation.
            # Protocol calls below do not disable any guard or edit private tables.
            f.sql("SET session_replication_role=replica;"+
                  f"INSERT INTO issues(id,workspace_id,project_id,name,external_source,external_id) VALUES('{rid}','{w}','{p}','Legacy','fixture','{key}');")
            committed = True
            try:
                f.sql(f.begin(op, 'review-request')+f.identity(op, rid, key)+f.finish(op, 400))
            except AssertionError:
                committed = False
            count = int(f.sql(f"SELECT count(*) FROM pcc407.identities WHERE creation_operation='{op}';"))
            alias_status = None
            if count:
                alias = harness.uid()
                f.sql(f.begin(alias, 'review-request')+f.identity(alias, harness.uid(), key)+'COMMIT;')
                alias_status = int(f.sql(f"SELECT status FROM pcc407.operations WHERE operation_id='{alias}';"))
            legacy_mutation_accepted = False
            if count and not foreign_namespace:
                update = harness.uid()
                try:
                    f.sql(f.begin(update, 'later-update')+f.lock(update, rid, 1)+
                          f"UPDATE issues SET name='Adopted after rejection' WHERE id='{rid}';"+f.finish(update))
                    legacy_mutation_accepted = True
                except AssertionError:
                    pass
            observations.append(dict(foreign_namespace=foreign_namespace,
                                     rejected_operation_committed=committed,
                                     permanent_identity_rows=count,
                                     later_alias_status=alias_status,
                                     legacy_mutation_accepted=legacy_mutation_accepted))
        print('CE01', json.dumps(observations))
        self.assertTrue(all(x['permanent_identity_rows']==0 for x in observations),
                        'A rejected creation must not adopt a legacy/foreign resource')

    @unittest.expectedFailure
    def test_CE02_ordinary_unprotected_restore_must_work(self):
        f = self.fixture
        rid = harness.uid()
        f.sql(f"INSERT INTO issues(id,workspace_id,project_id,name) VALUES('{rid}','{harness.W}','{harness.P}','Ordinary'); UPDATE issues SET deleted_at=now() WHERE id='{rid}';", user='plane')
        rejected = False
        reason = None
        try:
            f.sql(f"UPDATE issues SET deleted_at=NULL WHERE id='{rid}';", user='plane')
        except AssertionError as error:
            rejected = True
            reason = 'PCC407_TOMBSTONE_PERMANENT' if 'PCC407_TOMBSTONE_PERMANENT' in str(error) else 'OTHER_ERROR'
        print('CE02', json.dumps(dict(unprotected_restore_rejected=rejected, reason=reason)))
        self.assertFalse(rejected, 'Permanent tombstone rule must stay inside the protected scope')

    @unittest.expectedFailure
    def test_CE03_original_privilege_oracle_must_detect_bad_grant(self):
        f = self.fixture
        # Deliberate privilege mutant in the isolated fixture, NOT in candidate SQL.
        f.sql('GRANT SELECT,INSERT ON pcc407.operations TO plane;')
        original_test_survived = True
        forged_receipt_committed = False
        try:
            try:
                f.test_role_boundary_and_legacy_protected_write()
            except AssertionError:
                original_test_survived = False
            op = harness.uid()
            try:
                f.sql(f"INSERT INTO pcc407.operations(workspace_id,project_id,operation_id,request_bytes,status,result) VALUES('{harness.W}','{harness.P}','{op}',convert_to('forge','UTF8'),400,'{{}}');", user='plane')
                forged_receipt_committed = True
            except AssertionError:
                pass
        finally:
            f.sql('REVOKE SELECT,INSERT ON pcc407.operations FROM plane;')
        print('CE03', json.dumps(dict(privilege_mutant_only=True,
                                     original_test_still_passes=original_test_survived,
                                     valid_forged_receipt_committed=forged_receipt_committed)))
        self.assertFalse(original_test_survived and forged_receipt_committed,
                         'The published privilege test must kill this privilege mutant')


if __name__ == '__main__':
    unittest.main()
