# SPDX-License-Identifier: GPL-3.0-only
"""Synthetic boundaries for candidate AsciiDoc/HTML review, without network."""
import unittest
from testing.D5.source_profile_review import review_asciidoc, review_html

ADOC = 'include::other.adoc[]\n|===\n| Ref | Driver\n| R1 | Keep {party} literal.\n| R2 | Second.\n|===\n'
HTML = '<table><tr><th>Ref</th><th>Driver</th></tr><tr><td>R1</td><td><p>Keep &amp; preserve.</p></td></tr></table>'


class ProfileReview(unittest.TestCase):
    def test_asciidoc_keeps_attributes_and_does_not_follow_include(self):
        rows = review_asciidoc(ADOC, ['R1', 'R2'])
        self.assertEqual(rows[0], {'source_id':'R1', 'text':'Keep {party} literal.',
                                  'locator':{'line':4}})

    def test_asciidoc_duplicate_or_missing_header_is_rejected(self):
        for source in [ADOC + ADOC, ADOC.replace('| Ref | Driver', '| Other | Driver')]:
            with self.subTest(source=source):
                with self.assertRaises(ValueError): review_asciidoc(source, ['R1'])

    def test_asciidoc_does_not_silently_drop_multiline_cells_or_duplicate_ids(self):
        for source in [ADOC.replace('| R2 | Second.', '| R2\n| Second.'),
                       ADOC.replace('| R2 |', '| R1 |'), ADOC.rsplit('|===', 1)[0]]:
            with self.subTest(source=source):
                with self.assertRaises(ValueError): review_asciidoc(source, ['R1'])

    def test_html_decodes_entities_and_keeps_paragraph_boundaries(self):
        source = HTML.replace('Keep &amp; preserve.', 'One</p><p>Two &amp; three.')
        self.assertEqual(review_html(source, ['R1'])[0]['text'], 'One Two & three.')

    def test_html_rejects_active_or_explicitly_hidden_content(self):
        for content in ['<script>x()</script>', '<iframe></iframe>',
                        '<span hidden>secret</span>', '<span style="display:none">x</span>']:
            with self.subTest(content=content):
                with self.assertRaises(ValueError):
                    review_html(HTML.replace('Keep &amp; preserve.', content), ['R1'])

    def test_html_does_not_follow_links(self):
        source = HTML.replace('Keep &amp; preserve.', '<a href="https://example.invalid/">Text</a>')
        self.assertEqual(review_html(source, ['R1'])[0]['text'], 'Text')

    def test_html_rejects_nested_duplicate_and_unclosed_tables(self):
        for source in [HTML + HTML, HTML.replace('<p>', '<table><p>'),
                       HTML.replace('</table>', ''), HTML.replace('</td></tr>', '</td>')]:
            with self.subTest(source=source):
                with self.assertRaises(ValueError): review_html(source, ['R1'])

    def test_missing_or_duplicate_selection_is_rejected(self):
        for ids in [['MISSING'], ['R1', 'R1'], []]:
            with self.subTest(ids=ids):
                with self.assertRaises(ValueError): review_html(HTML, ids)

    def test_html_layout_columns_do_not_change_cell_text(self):
        source = HTML.replace('<table>', '<table><colgroup><col style="width:20%"><col></colgroup>')
        self.assertEqual(review_html(source, ['R1'])[0]['text'], 'Keep & preserve.')


class HTMLStructureBoundary(unittest.TestCase):
    def test_six_previously_accepted_ambiguous_structures_are_rejected(self):
        cases = {
            'mismatched_cell_close': HTML.replace('</td>', '</th>', 1),
            'unclosed_inline_tag': HTML.replace('<p>', '<strong><p>', 1),
            'unsupported_closing_tag': HTML.replace('</table>', '</script></table>'),
            'row_span_changes_coordinates': HTML.replace('<td>R1', '<td rowspan="2">R1'),
            'column_span_changes_coordinates': HTML.replace('<td>R1', '<td colspan="2">R1'),
            'duplicate_hidden_attribute': HTML.replace('<p>', '<p aria-hidden="true" aria-hidden="false">')}
        for name, source in cases.items():
            with self.subTest(case=name):
                with self.assertRaises(ValueError): review_html(source, ['R1'])

    def test_layout_and_inline_balancing_preserve_text_and_coordinates(self):
        source = HTML.replace('<table>', '<table><colgroup><col/><col></colgroup><tbody>')
        source = source.replace('</table>', '</tbody></table>')
        source = source.replace('Keep &amp; preserve.', '<strong>One</strong><br/><em>Two</em>')
        self.assertEqual(review_html(source, ['R1']),
                         [{'source_id':'R1', 'text':'One Two', 'locator':{'table_row':2}}])

    def test_inline_tags_outside_cells_and_nested_paragraphs_are_rejected(self):
        for source in [HTML.replace('<table>', '<span><table>'),
                       HTML.replace('<p>', '<p><p>').replace('</p>', '</p></p>')]:
            with self.subTest(source=source):
                with self.assertRaises(ValueError): review_html(source, ['R1'])

    def test_explicit_aria_hidden_case_and_whitespace_cannot_bypass_check(self):
        for value in ['TRUE', ' true ', 'True']:
            with self.subTest(value=value):
                source = HTML.replace('<p>', '<p aria-hidden="' + value + '">')
                with self.assertRaises(ValueError): review_html(source, ['R1'])

    def test_explicit_unit_spans_are_supported_without_merging_cells(self):
        source = HTML.replace('<td>', '<td rowspan="1" colspan="1">')
        self.assertEqual(review_html(source, ['R1']), review_html(HTML, ['R1']))
