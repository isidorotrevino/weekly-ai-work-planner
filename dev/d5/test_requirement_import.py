# SPDX-License-Identifier: GPL-3.0-only
"""Pure preparation boundaries, using independently pinned synthetic sources."""
import base64
from copy import deepcopy
import hashlib
import json
import unittest
from testing.D5.import_reconstruction import canonical, envelope, reconstruct_candidate
from testing.D5.test_import_reconstruction import fixture
from dev.d5.requirement_import import prepare, plan_digest, transaction
from unittest.mock import patch


def inputs():
    args = list(fixture()); basis = json.loads(args[0])['manifest']
    basis['identity_ledger']['project'].update(code='SYNTHETIC',name='Synthetic review',workflow_type='DRIVE_PLANE')
    for source in basis['source_documents_and_revisions_candidate'].values(): source['capture_grade']='SYNTHETIC'
    args[0] = canonical(envelope(basis)); args[1] = hashlib.sha256(args[0]).hexdigest()
    return [canonical(envelope(reconstruct_candidate(*args))), *args]


def sample_plan():
    return prepare(*inputs(), project_settings={'priority':'P2','deferral_allowed':False})


class ImportPreparation(unittest.TestCase):
    def test_six_drafts_seven_links_and_three_durable_capture_payloads(self):
        plan = sample_plan()
        self.assertEqual(len(plan['requirements']), 6)
        self.assertEqual(sum(len(x['links']) for x in plan['requirements']), 7)
        for source in plan['sources']:
            self.assertEqual(hashlib.sha256(base64.b64decode(source['bytes_base64'])).hexdigest(), source['sha256'])
        self.assertEqual(plan['project']['status'], 'PAUSED')
        self.assertFalse(plan['scope']['Plane_dispatch_permitted'])

    def test_implicit_project_defaults_are_not_accepted(self):
        for settings in [{}, {'priority':'P2'}, {'priority':'P2','deferral_allowed':1}]:
            with self.subTest(settings=settings):
                with self.assertRaises(ValueError): prepare(*inputs(),project_settings=settings)

    def test_resealed_candidate_mutation_still_requires_independent_reconstruction(self):
        args = inputs(); changed = json.loads(args[0])['manifest']
        changed['entries'][0]['d2_candidate']['title_candidate']='forged'
        args[0] = canonical(envelope(changed))
        with self.assertRaises(ValueError): prepare(*args,project_settings={'priority':'P2','deferral_allowed':False})

    def test_whole_plan_including_defaults_and_capture_bytes_is_bound(self):
        plan = sample_plan(); pin = plan_digest(plan)
        for part in ['defaults','bytes','title']:
            altered = deepcopy(plan)
            if part=='defaults': altered['project']['deferral_allowed']=True
            elif part=='bytes': altered['sources'][0]['bytes_base64']=''
            else: altered['requirements'][0]['title']='different'
            self.assertNotEqual(plan_digest(altered),pin)
            with self.assertRaises(ValueError): transaction(altered,approved_digest=pin,sql_template='NO_SQL_EXECUTED')

    def test_preparation_does_not_open_candidate_supplied_paths(self):
        arguments = inputs()
        with patch('builtins.open', side_effect=AssertionError('unexpected file read')):
            plan = prepare(*arguments, project_settings={'priority':'P2','deferral_allowed':False})
        self.assertEqual(len(plan['sources']),3)


if __name__ == '__main__': unittest.main()
