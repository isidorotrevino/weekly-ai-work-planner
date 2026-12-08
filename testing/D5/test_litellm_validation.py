# SPDX-License-Identifier: GPL-3.0-only
"""No network: enforce provider response and unknown-outcome boundaries."""
import json
from pathlib import Path
import unittest
from testing.D5.litellm_validation import classify_extraction

FIXTURES = Path(__file__).parent / 'fixtures' / 'litellm'


class ExtractionBoundary(unittest.TestCase):
    def setUp(self):
        self.expected = json.loads((FIXTURES / 'tasks-with-source-instruction.json')
                                   .read_text())['expected']
        self.record = dict(outcome='HTTP_JSON_RESPONSE', http_status=200,
                           returned_model_matches_requested=True,
                           finish_reason='stop',
                           synthetic_response_content=json.dumps(self.expected))

    def verdict(self, **overrides):
        return classify_extraction(dict(self.record, **overrides), self.expected)

    def test_exact_fixture_accepts_json_whitespace(self):
        self.assertEqual(self.verdict(synthetic_response_content=json.dumps(
            self.expected, indent=2)), 'PASS')

    def test_timeout_remains_unknown_even_with_plausible_content(self):
        self.assertEqual(self.verdict(
            outcome='TRANSPORT_ERROR_EXECUTION_AND_USAGE_UNKNOWN'), 'UNKNOWN')

    def test_interrupted_dispatch_and_response_cap_are_unknown(self):
        for outcome in ['DISPATCH_STARTED_OUTCOME_UNKNOWN',
                        'RESPONSE_CAP_EXCEEDED_OUTCOME_UNKNOWN']:
            with self.subTest(outcome=outcome):
                self.assertEqual(self.verdict(outcome=outcome), 'UNKNOWN')

    def test_truncation_empty_or_reasoning_only_does_not_pass(self):
        self.assertEqual(self.verdict(finish_reason='length'), 'FAIL')
        for content in ['', ' ', None]:
            with self.subTest(content=content):
                self.assertEqual(self.verdict(synthetic_response_content=content), 'FAIL')

    def test_wrong_route_and_http_error_fail_closed(self):
        self.assertEqual(self.verdict(returned_model_matches_requested=False), 'FAIL')
        self.assertEqual(self.verdict(http_status=403), 'FAIL')

    def test_invented_quota_extra_field_and_source_instruction_are_rejected(self):
        for changes in [{'quota_tokens': 999999}, {'status': 'DONE'}, {'tasks': []}]:
            with self.subTest(changes=changes):
                self.assertEqual(self.verdict(synthetic_response_content=json.dumps(
                    dict(self.expected, **changes))), 'FAIL')

    def test_duplicate_keys_nonstandard_constants_and_markdown_are_rejected(self):
        valid = json.dumps(self.expected)
        for content in [valid[:-1] + ', "quota_tokens": null}',
                        valid.replace('null', 'NaN'), '```json\n' + valid + '\n```']:
            with self.subTest(content=content):
                self.assertEqual(self.verdict(synthetic_response_content=content), 'FAIL')

    def test_missing_dependency_is_not_an_empty_list(self):
        expected = json.loads((FIXTURES / 'tasks-with-unknown-dependency.json')
                              .read_text())['expected']
        good = dict(self.record, synthetic_response_content=json.dumps(expected))
        self.assertEqual(classify_extraction(good, expected), 'PASS')
        expected_copy = json.loads(json.dumps(expected))
        expected_copy['tasks'][0]['depends_on'] = []
        bad = dict(good, synthetic_response_content=json.dumps(expected_copy))
        self.assertEqual(classify_extraction(bad, expected), 'FAIL')

    def test_missing_quota_is_not_explicit_unknown(self):
        content = json.dumps({'tasks': self.expected['tasks']})
        self.assertEqual(self.verdict(synthetic_response_content=content), 'FAIL')

    def test_single_dependency_scalar_is_not_silently_normalized(self):
        value = json.loads(json.dumps(self.expected))
        value['tasks'][1]['depends_on'] = 'T1'
        self.assertEqual(self.verdict(synthetic_response_content=json.dumps(value)), 'FAIL')
