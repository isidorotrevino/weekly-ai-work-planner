# SPDX-License-Identifier: GPL-3.0-only
import json
import unittest
from testing.D5.source_locator import encode_locator, decode_locator

PIN = 'a' * 64
SPACE = 'OBSERVED_ORIGINAL_UTF8_LINES'


class LocatorText(unittest.TestCase):
    def test_roundtrip_three_explicit_coordinate_spaces(self):
        for space, pos in [(SPACE, {'line': 12}),
                           ('OBSERVED_HTML_TABLE_FRAGMENT_ROWS', {'table_row': 2}),
                           ('OBSERVED_ATTRIBUTE_FILE', {'attribute_name': 'party'})]:
            with self.subTest(space=space):
                text = encode_locator(PIN, space, pos)
                self.assertIsInstance(text, str)
                self.assertEqual(decode_locator(text)['position'], pos)

    def test_noncanonical_whitespace_order_and_duplicates_are_rejected(self):
        text = encode_locator(PIN, SPACE, {'line': 12})
        alternatives = [text + '\n', json.dumps(json.loads(text), indent=2),
                        text[:-1] + ',"schema":"d5.source-locator.v1"}']
        for value in alternatives:
            with self.subTest(value=value):
                with self.assertRaises(ValueError): decode_locator(value)

    def test_rejects_bool_zero_float_and_wrong_coordinate_kind(self):
        for pos in [{'line': True}, {'line': 0}, {'line': 1.0}, {'table_row': 2},
                    {'line': 1, 'other': 2}]:
            with self.subTest(pos=pos):
                with self.assertRaises(ValueError): encode_locator(PIN, SPACE, pos)

    def test_unknown_space_malformed_pin_and_html_header_are_rejected(self):
        for pin, space, pos in [(PIN, 'BROWSER_RENDERED', {'line': 1}),
                                ('X' * 64, SPACE, {'line': 1}),
                                (PIN, 'OBSERVED_HTML_TABLE_FRAGMENT_ROWS', {'table_row': 1})]:
            with self.subTest(space=space):
                with self.assertRaises(ValueError): encode_locator(pin, space, pos)

    def test_plain_objects_and_unknown_fields_are_rejected(self):
        with self.assertRaises(ValueError): decode_locator({'line': 12})
        value = json.loads(encode_locator(PIN, SPACE, {'line': 12}))
        value['approved'] = True
        with self.assertRaises(ValueError): decode_locator(json.dumps(value))
