# SPDX-License-Identifier: GPL-3.0-only
"""Synthetic import-contract checks; no credentials, network or database."""
import unittest
from testing.D5.import_contract import resolve_literal_attribute, requirement_key, plane_mirror

DOC_A = '11111111-1111-4111-8111-111111111111'
DOC_B = '22222222-2222-4222-8222-222222222222'
REQ = '33333333-3333-4333-8333-333333333333'
STATE = '44444444-4444-4444-8444-444444444444'


class ImportContract(unittest.TestCase):
    def test_literal_context_resolution_does_not_mutate_source(self):
        source = 'Keep {party} separate.'
        context = '// Flat literal context\n:party: Example party\n'
        self.assertEqual(resolve_literal_attribute(source, context, 'party'),
                         'Keep Example party separate.')
        self.assertEqual(source, 'Keep {party} separate.')

    def test_missing_duplicate_or_recursive_attribute_is_rejected(self):
        for context in ['', ':party: First\n:party: Second\n', ':party: {other}\n']:
            with self.subTest(context=context):
                with self.assertRaises(ValueError):
                    resolve_literal_attribute('{party}', context, 'party')

    def test_other_unresolved_attribute_is_not_silently_kept_as_resolved(self):
        with self.assertRaises(ValueError):
            resolve_literal_attribute('{party} {other}', ':party: Example\n', 'party')

    def test_key_uses_document_identity_not_shared_source_id_alone(self):
        self.assertNotEqual(requirement_key(DOC_A, 'R1'), requirement_key(DOC_B, 'R1'))
        self.assertEqual(requirement_key(DOC_A, 'R1'), DOC_A + ':R1')

    def test_invalid_identity_is_rejected(self):
        for doc, key in [('not-a-uuid','R1'), (DOC_A,'R1\n'), (DOC_A,'')]:
            with self.subTest(doc=doc, key=key):
                with self.assertRaises(ValueError): requirement_key(doc,key)

    def test_revision_text_change_keeps_correlation_but_target_change_does_not(self):
        a = plane_mirror(REQ, 'Original', 'gdrive:file:synthetic', STATE, 'target-A')
        b = plane_mirror(REQ, 'Revised', 'gdrive:file:synthetic', STATE, 'target-A')
        c = plane_mirror(REQ, 'Original', 'gdrive:file:synthetic', STATE, 'target-B')
        self.assertEqual(a['correlation_key'], b['correlation_key'])
        self.assertNotEqual(a['correlation_key'], c['correlation_key'])
        self.assertNotEqual(a['fields_candidate'], b['fields_candidate'])

    def test_html_is_escaped_without_losing_plain_name_or_inventing_type(self):
        result = plane_mirror(REQ, '<script>x</script>', 'x<&', STATE, 'target-A')
        self.assertNotIn('<script>', result['fields_candidate']['description_html'])
        self.assertIn('&lt;script&gt;', result['fields_candidate']['description_html'])
        self.assertEqual(result['internal_type'], 'REQUIREMENT')
        self.assertEqual(result['fields_candidate']['external_id'], REQ)
        self.assertEqual(set(result['fields_candidate']), {'name','description_html','state','external_source','external_id'})

    def test_mirror_is_not_permission_or_remote_deduplication(self):
        result = plane_mirror(REQ, 'Requirement', 'source', STATE, 'target-A')
        self.assertFalse(result['write_permitted'])
        self.assertFalse(result['remote_deduplication_proven'])
        self.assertIsNone(result['http_request'])

    def test_long_titles_are_not_silently_truncated(self):
        with self.assertRaises(ValueError): plane_mirror(REQ, 'x' * 250, 'source', STATE, 'A')

    def test_unsupported_context_is_rejected_without_processing(self):
        cases = [':party: Example\n:party!:\n', ':party: Example\n:!party:\n',
                 '////\n:party: Example\n////\n',
                 'ifdef::absent[]\n:party: Example\nendif::[]\n',
                 'include::unread.adoc[]\n:party: Example\n',
                 ':party: Example\n:other: {reference}\n',
                 ' :party: Example\n', '// invalid\x00comment\n:party: Example\n']
        for context in cases:
            with self.subTest(context=context):
                with self.assertRaises(ValueError):
                    resolve_literal_attribute('Keep {party}.', context, 'party')

    def test_boolean_other_attributes_and_line_comments_are_literal_only(self):
        context = '// :party: Ignored\n:flag:\n:party: Example\n'
        self.assertEqual(resolve_literal_attribute('{party}', context, 'party'), 'Example')

    def test_terminal_backslash_and_hard_continuation_are_rejected(self):
        slash = chr(92)
        for suffix in [' ' + slash, ' + ' + slash, ' ' + slash + ' \t', slash]:
            with self.subTest(suffix=suffix):
                context = ':party: Example' + suffix + '\n:other: Tail\n'
                with self.assertRaises(ValueError):
                    resolve_literal_attribute('{party}', context, 'party')

    def test_noncanonical_declaration_names_are_rejected_without_folding(self):
        contexts = [':party: Example\n:PARTY: Different\n',
                    ':PARTY: Different\n:party: Example\n',
                    ':PARTY: Example\n', ':party: Example\n:Other: Value\n',
                    ':-party: Example\n']
        for context in contexts:
            with self.subTest(context=context):
                with self.assertRaises(ValueError):
                    resolve_literal_attribute('{party}', context, 'party')

    def test_selector_name_must_already_be_canonical(self):
        for name in ['Party', 'PARTY', '-party', 'x' * 65]:
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    resolve_literal_attribute('{' + name + '}', ':' + name + ': Example\n', name)

    def test_value_case_plus_and_internal_backslash_remain_literal(self):
        value = 'Example C++ ' + chr(92) + 'folder'
        context = '// :PARTY: Ignored comment\n:party: ' + value + '\n'
        self.assertEqual(resolve_literal_attribute('{party}', context, 'party'), value)
