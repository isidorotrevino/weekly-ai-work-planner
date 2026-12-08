# SPDX-License-Identifier: GPL-3.0-only
"""Negative handoff cases use synthetic data only; never contact Plane or SQL."""
from copy import deepcopy
import unittest
from dev.d5.plane_handoff_review import review
from dev.d5.requirement_import import plan_digest
from dev.d5.test_import_audit import fixture
from dev.d5.test_requirement_import import inputs


def review_inputs():
    plan, snapshot = fixture()
    approval = dict(plan_sha256=plan_digest(plan),scope='ONLY_THIS_D2_DRAFT_LOT',
                    Plane_dispatch_permitted=False,admission_granted=False)
    packet = dict(schema='d5.i401.blocked-plane-handoff.v1',state='REVIEW_ONLY_NOT_DISPATCHABLE',
                  D2_plan_sha256=plan_digest(plan),D2_receipt=deepcopy(snapshot['receipt']),
                  projection_intents=deepcopy(snapshot['intents']),transport_request=None,
                  allowed_client_attempts=0,Plane_dispatch_permitted=False,admitted=False,D5_closed=False)
    return packet, plan, approval, snapshot, inputs()[4]


class HandoffBoundary(unittest.TestCase):
    def test_exact_packet_remains_blocked_and_order_is_not_identity(self):
        args = review_inputs()
        original = review(*args)
        args[0]['projection_intents'].reverse()
        self.assertEqual(review(*args), original)
        self.assertEqual(original['distinct_local_correlations'], 6)
        self.assertIs(original['Plane_dispatch_permitted'], False)
        self.assertIs(original['remote_uniqueness_or_conditional_write_guarantee_proven'], False)

    def test_flags_attempts_or_extra_transport_metadata_cannot_enable_dispatch(self):
        changes = [('transport_request',{'method':'POST'}),('allowed_client_attempts',1),
                   ('allowed_client_attempts',False),('Plane_dispatch_permitted',True),
                   ('admitted',True),('D5_closed',True),('extra_endpoint','unexpected')]
        for key, value in changes:
            with self.subTest(key=key,value=value):
                args = review_inputs(); args[0][key] = value
                with self.assertRaises(ValueError): review(*args)

    def test_incomplete_duplicate_or_changed_intents_do_not_pass_same_receipt_counts(self):
        for case in ['missing','duplicate','state','payload','receipt','pin']:
            with self.subTest(case=case):
                args = review_inputs(); packet = args[0]
                if case == 'missing': packet['projection_intents'].pop()
                elif case == 'duplicate': packet['projection_intents'][-1] = deepcopy(packet['projection_intents'][0])
                elif case == 'state': packet['projection_intents'][0]['state'] = 'READY'
                elif case == 'payload': packet['projection_intents'][0]['payload']['fields_candidate']['name'] = 'changed'
                elif case == 'receipt': packet['D2_receipt']['receipt']['requirements'] = 7
                else: packet['D2_plan_sha256'] = '0'*64
                with self.assertRaises(ValueError): review(*args)

    def test_independent_namespace_or_backlog_drift_is_rejected(self):
        for field, value in [('base_url','https://other.example.invalid'),('workspace_slug','other'),
                             ('project_id','00000000-0000-4000-8000-000000000099'),
                             ('backlog_state_id','00000000-0000-4000-8000-000000000098'),('read_only',False)]:
            with self.subTest(field=field):
                args = review_inputs(); args[4][field] = value
                with self.assertRaises(ValueError): review(*args)

    def test_D2_approval_does_not_authorize_Plane_or_unrelated_plan(self):
        for field, value in [('scope','PLANE_DISPATCH'),('plan_sha256','0'*64),
                             ('Plane_dispatch_permitted',True),('admission_granted',True)]:
            with self.subTest(field=field):
                args = review_inputs(); args[2][field] = value
                with self.assertRaises(ValueError): review(*args)


if __name__ == '__main__': unittest.main()
