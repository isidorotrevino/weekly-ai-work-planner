# SPDX-License-Identifier: GPL-3.0-only
"""Conservative roundtrip observations, without network or product execution."""
import unittest
from dev.d5.plane_html_observation import classify


class HTMLObservation(unittest.TestCase):
    def test_exact_and_observed_wrapper(self):
        for html in ['<p>A &amp; B</p>', '<h2>Scope</h2><ul><li>A</li></ul>',
                     '<div><p>Already wrapped</p></div>']:
            with self.subTest(html=html):
                self.assertEqual(classify(html, html), 'EXACT')
                self.assertEqual(classify(html, '<div>'+html+'</div>'),
                                 'SINGLE_LITERAL_DIV_WRAPPER')

    def test_near_matches_never_hide_content_or_structure_changes(self):
        html = '<p>A &amp; B</p>'
        variants = [
            '<div class="x">'+html+'</div>',
            '<div><div>'+html+'</div></div>',
            '<div>'+html+'<p>Extra</p></div>',
            '<div><p>A & B</p></div>',
            '<div><p>A &amp; C</p></div>',
            '<DIV>'+html+'</DIV>',
            '<div> '+html+'</div>',
            '<div>'+html+'</div>\n',
            '<div><script>alert(1)</script>'+html+'</div>',
        ]
        for observed in variants:
            with self.subTest(observed=observed):
                self.assertEqual(classify(html, observed), 'UNVERIFIED')

    def test_missing_empty_or_non_string_values_are_unverified(self):
        for submitted, observed in [(None, None), ('', ''), ('', '<div></div>'),
                                    ('<p>A</p>', None), ({}, {})]:
            with self.subTest(submitted=submitted, observed=observed):
                self.assertEqual(classify(submitted, observed), 'UNVERIFIED')


if __name__ == '__main__':
    unittest.main()
