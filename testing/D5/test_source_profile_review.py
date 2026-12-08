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
