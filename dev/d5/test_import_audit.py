# SPDX-License-Identifier: GPL-3.0-only
"""Synthetic corruption/reconciliation cases; no Docker, files or network."""
from copy import deepcopy
import unittest
from unittest.mock import patch
from dev.d5.import_audit import BUSINESS_TABLES, check, read_snapshot
from dev.d5.requirement_import import plan_digest
from dev.d5.test_requirement_import import sample_plan


def fixture():
    p = sample_plan()
    snapshot = {'project':dict(p['project'], row_version=0, priority_weight_override=None),
                'documents':[], 'revisions':[], 'blobs':[], 'requirements':[], 'links':[], 'intents':[],
                'business_counts':dict.fromkeys(BUSINESS_TABLES, 0)}
    for s in p['sources']:
        snapshot['documents'].append(dict(id=s['document_id'],project_id=p['project']['id'],source_type='GOOGLE_DRIVE',source_uri=s['source_uri'],current_revision_id=None))
        snapshot['revisions'].append(dict(id=s['revision_id'],document_id=s['document_id'],sha256=s['sha256'],content_ref=s['content_ref'],external_revision=None))
        snapshot['blobs'].append({k:s[k] for k in ('sha256','bytes_base64','capture_grade')})
    for r in p['requirements']:
        snapshot['requirements'].append(dict(id=r['id'],project_id=p['project']['id'],requirement_key=r['key'],title=r['title'],description=r['description'],status='DRAFT',row_version=0))
        snapshot['links'].extend(dict(requirement_id=r['id'],**link) for link in r['links'])
        snapshot['intents'].append(dict(project_id=p['project']['id'],proposal_id=p['proposal_id'],requirement_id=r['id'],state='BLOCKED_REVIEW',payload=r['plane_candidate']))
    response = dict(status='DRAFT_IMPORTED_NOT_ADMITTED',project_id=p['project']['id'],proposal_id=p['proposal_id'],plan_sha256=plan_digest(p),sources=3,requirements=6,source_links=7,projection_intents=6,write_permitted=False,D5_closed=False)
    snapshot['receipt'] = dict(project_id=p['project']['id'],proposal_id=p['proposal_id'],plan_sha256=plan_digest(p),candidate_sha256=p['candidate_sha256'],receipt=response)
    return p, snapshot


class PersistedImportAudit(unittest.TestCase):
    def test_exact_persisted_lot_remains_unadmitted(self):
        plan, snapshot = fixture()
        result = check(plan, snapshot)
        self.assertEqual(result['requirements'], 6)
        self.assertEqual(result['blocked_intents'], 6)
        self.assertIs(result['Plane_dispatch_permitted'], False)
        self.assertIs(result['D5_closed'], False)

    def test_receipt_counts_do_not_excuse_missing_or_changed_rows(self):
        plan, source = fixture()
        mutations = [('missing_requirement',lambda s:s['requirements'].pop()),
                     ('changed_title',lambda s:s['requirements'][0].update(title='changed')),
                     ('changed_link',lambda s:s['links'][0].update(source_locator='{}')),
                     ('source_owner',lambda s:s['documents'][0].update(project_id=plan['proposal_id'])),
                     ('selected_head',lambda s:s['documents'][0].update(current_revision_id=plan['sources'][0]['revision_id'])),
                     ('blob_bytes',lambda s:s['blobs'][0].update(bytes_base64='Y2hhbmdlZA=='))]
        for name, mutate in mutations:
            with self.subTest(case=name):
                snapshot = deepcopy(source); mutate(snapshot)
                with self.assertRaises(ValueError): check(plan, snapshot)

    def test_changed_receipt_pin_block_or_outbound_payload_is_rejected(self):
        plan, source = fixture()
        for target in ['pin','state','payload','quota']:
            snapshot = deepcopy(source)
            if target == 'pin': snapshot['receipt']['plan_sha256'] = '0'*64
            elif target == 'state': snapshot['intents'][0]['state'] = 'READY'
            elif target == 'payload': snapshot['intents'][0]['payload']['fields_candidate']['name'] = 'changed'
            else: snapshot['business_counts']['d2.accounts'] = 1
            with self.subTest(target=target):
                with self.assertRaises(ValueError): check(plan,snapshot)

    def test_numeric_zero_cannot_impersonate_boolean_proof_flags(self):
        plan, source = fixture()
        for target in ['receipt','payload','project']:
            snapshot = deepcopy(source)
            if target == 'receipt': snapshot['receipt']['receipt']['write_permitted'] = 0
            elif target == 'payload': snapshot['intents'][0]['payload']['write_permitted'] = 0
            else: snapshot['project']['deferral_allowed'] = 0
            with self.subTest(target=target):
                with self.assertRaises(ValueError): check(plan,snapshot)

    def test_read_snapshot_uses_a_single_read_only_transaction(self):
        plan, _ = fixture()
        with patch('dev.d5.import_audit.db.sql', return_value='{}') as sql:
            self.assertEqual(read_snapshot(plan), {})
        query = sql.call_args.args[0]
        self.assertTrue(query.startswith('BEGIN ISOLATION LEVEL REPEATABLE READ READ ONLY;'))
        self.assertTrue(query.endswith('ROLLBACK;\n'))


if __name__ == '__main__': unittest.main()
