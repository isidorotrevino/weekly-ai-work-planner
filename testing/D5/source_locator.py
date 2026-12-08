# SPDX-License-Identifier: GPL-3.0-only
"""Canonical TEXT locators for candidate review; no database operations."""
import json
import re

SCHEMA = 'd5.source-locator.v1'
SPACES = {
    'OBSERVED_ORIGINAL_UTF8_LINES': 'line',
    'OBSERVED_HTML_TABLE_FRAGMENT_ROWS': 'table_row',
    'OBSERVED_ATTRIBUTE_FILE': 'attribute_name',
}


def encode_locator(capture_sha256, coordinate_space, position):
    if (type(capture_sha256) is not str
            or re.fullmatch(r'[a-f0-9]{64}', capture_sha256) is None
            or type(coordinate_space) is not str or coordinate_space not in SPACES
            or type(position) is not dict or set(position) != {SPACES[coordinate_space]}):
        raise ValueError('INVALID_SOURCE_LOCATOR')
    key = SPACES[coordinate_space]
    value = position[key]
    if key == 'attribute_name':
        if type(value) is not str or re.fullmatch(r'[A-Za-z0-9_-]{1,64}', value) is None:
            raise ValueError('INVALID_ATTRIBUTE_LOCATOR')
    elif type(value) is not int or not (2 if key == 'table_row' else 1) <= value <= 2**31 - 1:
        raise ValueError('INVALID_ROW_LOCATOR')
    return json.dumps({'schema': SCHEMA, 'capture_sha256': capture_sha256,
                       'coordinate_space': coordinate_space, 'position': position},
                      ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)


def decode_locator(text):
    if type(text) is not str or len(text) > 1024:
        raise ValueError('INVALID_LOCATOR_TEXT')
    try:
        value = json.loads(text)
        if type(value) is not dict or set(value) != {
                'schema', 'capture_sha256', 'coordinate_space', 'position'} or value['schema'] != SCHEMA:
            raise ValueError('INVALID_LOCATOR_SCHEMA')
        expected = encode_locator(value['capture_sha256'], value['coordinate_space'], value['position'])
        if text != expected:
            raise ValueError('NONCANONICAL_LOCATOR_TEXT')
        return value
    except (ValueError, TypeError, RecursionError) as error:
        raise ValueError('INVALID_LOCATOR_TEXT') from error
