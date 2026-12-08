# SPDX-License-Identifier: GPL-3.0-only
"""Synthetic replay of the boundary from extraction to private review."""
from copy import deepcopy
import json
import unittest
from testing.D5.integration_handoff import build_review_packet


def sample(namespace='source-A'):
    expected = {'requirements':[{'source_id':'R1', 'text':'Synthetic requirement',
                                 'depends_on':None}], 'quota_tokens':None}
    return {'source_namespace':namespace, 'capture_sha256':'a' * 64,
            'expected':expected,
            'record':{'outcome':'HTTP_JSON_RESPONSE', 'http_status':200,
                      'returned_model_matches_requested':True, 'finish_reason':'stop',
                      'synthetic_response_content':json.dumps(expected)}}


def packet(samples):
    return build_review_packet(samples, plane_project_verified=True, plane_read_only=True)


class HandoffBoundary(unittest.TestCase):
    def test_pass_is_review_only_and_does_not_authorize_writes(self):
        result = packet([sample()])
        self.assertEqual(result['state'], 'REVIEW_ONLY_NOT_ADMITTED')
        self.assertFalse(result['external_write_permitted'])
        self.assertFalse(result['D2_write_permitted'])
        self.assertIsNone(result['quota_tokens'])

    def test_shared_id_from_two_sources_stays_separate(self):
        result = packet([sample('source-A'), sample('source-B')])
        self.assertEqual(len(result['candidates']), 2)
        self.assertNotEqual(result['candidates'][0]['source_namespace'],
                            result['candidates'][1]['source_namespace'])

    def test_duplicate_identity_within_source_is_rejected(self):
        value = sample()
        value['expected']['requirements'] *= 2
        value['record']['synthetic_response_content'] = json.dumps(value['expected'])
        with self.assertRaisesRegex(ValueError, 'INVALID_REQUIREMENT'):
            packet([value])
        with self.assertRaisesRegex(ValueError, 'DUPLICATE_NAMESPACE'):
            packet([sample(), sample()])

    def test_mismatch_and_uncertain_transport_do_not_make_review_candidates(self):
        for changes in [{'synthetic_response_content':'{}'},
                        {'outcome':'TRANSPORT_ERROR_EXECUTION_AND_USAGE_UNKNOWN'},
                        {'finish_reason':'length'}]:
            with self.subTest(changes=changes):
                value = sample(); value['record'].update(changes)
                with self.assertRaisesRegex(ValueError, 'EXTRACTION_NOT_VALIDATED'):
                    packet([value])

    def test_read_only_cannot_be_promoted_by_this_helper(self):
        with self.assertRaisesRegex(ValueError, 'READ_ONLY_REQUIRED'):
            build_review_packet([sample()], plane_project_verified=True, plane_read_only=False)

    def test_returned_packet_is_detached_from_source_expectations(self):
        value = sample(); before = deepcopy(value)
        result = packet([value]); result['candidates'][0]['text'] = 'edited'
        self.assertEqual(value, before)

    def test_inferred_dependency_or_capacity_is_rejected_even_if_model_agrees(self):
        for key in ['dependency', 'quota']:
            with self.subTest(key=key):
                value = sample()
                if key == 'dependency': value['expected']['requirements'][0]['depends_on'] = []
                else: value['expected']['quota_tokens'] = 999999
                value['record']['synthetic_response_content'] = json.dumps(value['expected'])
                with self.assertRaises(ValueError): packet([value])

    def test_capture_pin_must_be_present(self):
        value = sample(); value['capture_sha256'] = ''
        with self.assertRaisesRegex(ValueError, 'INVALID_CAPTURE_PIN'): packet([value])
