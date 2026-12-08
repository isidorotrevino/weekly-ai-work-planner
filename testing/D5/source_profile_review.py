# SPDX-License-Identifier: GPL-3.0-only
"""Experimental, offline table review; not an approved source_ingest profile."""
from html.parser import HTMLParser
import re

MAX_TEXT = 2 * 1024 * 1024


def _select(rows, selected_ids):
    if (type(selected_ids) is not list or not 1 <= len(selected_ids) <= 100
            or any(type(x) is not str or not re.fullmatch(r'[A-Za-z0-9_-]{1,64}', x)
                   for x in selected_ids) or len(set(selected_ids)) != len(selected_ids)):
        raise ValueError('INVALID_SELECTION')
    by_id = {}
    for key, text, locator in rows:
        if not key or key in by_id or not text:
            raise ValueError('EMPTY_OR_DUPLICATE_ROW')
        by_id[key] = dict(source_id=key, text=text, locator=locator)
    if any(key not in by_id for key in selected_ids):
        raise ValueError('MISSING_SELECTED_ID')
    return [by_id[key] for key in selected_ids]


def review_asciidoc(text, selected_ids):
    """One literal Ref/Driver pipe table. Never expand attributes or includes.

    This restricted diagnostic does not claim general AsciiDoc grammar support.
    """
    if type(text) is not str or len(text.encode('utf-8')) > MAX_TEXT or '\0' in text:
        raise ValueError('INVALID_SOURCE')
    tables, block = [], None
    for number, line in enumerate(text.splitlines(), 1):
        if line.strip() == '|===':
            if block is None:
                block = []
            else:
                tables.append(block); block = None
        elif block is not None and line.strip():
            block.append((number, line))
    if block is not None:
        raise ValueError('UNTERMINATED_TABLE')
    matches = [table for table in tables if table and
               [x.strip() for x in table[0][1].split('|')[1:]] == ['Ref', 'Driver']]
    if len(matches) != 1:
        raise ValueError('UNIQUE_HEADER_REQUIRED')
    rows = []
    for number, line in matches[0][1:]:
        cells = [x.strip() for x in line.split('|')[1:]] if line.startswith('|') else []
        if len(cells) != 2:
            raise ValueError('INLINE_TWO_CELL_ROWS_REQUIRED')
        rows.append((cells[0], cells[1], {'line': number}))
    return _select(rows, selected_ids)


class _Table(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.count = 0; self.in_table = False; self.rows = []; self.row = None; self.cell = None

    def handle_starttag(self, tag, attrs):
        if tag not in {'table', 'colgroup', 'col', 'thead', 'tbody', 'tr', 'th', 'td', 'p',
                       'strong', 'em', 'code', 'span', 'br', 'a'}:
            raise ValueError('UNSUPPORTED_HTML_TAG')
        attributes = dict(attrs)
        if ('hidden' in attributes or attributes.get('aria-hidden') == 'true'
                or re.search(r'display\s*:\s*none|visibility\s*:\s*hidden',
                             attributes.get('style') or '', re.I)):
            raise ValueError('EXPLICITLY_HIDDEN_CONTENT')
        if tag == 'table':
            if self.in_table: raise ValueError('NESTED_TABLE')
            self.in_table = True; self.count += 1
        elif tag == 'tr':
            if not self.in_table or self.row is not None: raise ValueError('INVALID_ROW')
            self.row = []
        elif tag in ('td', 'th'):
            if self.row is None or self.cell is not None: raise ValueError('INVALID_CELL')
            self.cell = []
        elif tag in ('p', 'br') and self.cell is not None:
            self.cell.append(' ')

    def handle_data(self, data):
        if self.cell is not None: self.cell.append(data)
        elif data.strip(): raise ValueError('TEXT_OUTSIDE_CELL')

    def handle_endtag(self, tag):
        if tag in ('td', 'th'):
            if self.cell is None: raise ValueError('INVALID_CELL')
            self.row.append(' '.join(''.join(self.cell).split())); self.cell = None
        elif tag == 'tr':
            if self.row is None or self.cell is not None: raise ValueError('INVALID_ROW')
            self.rows.append(self.row); self.row = None
        elif tag == 'table':
            if not self.in_table or self.row is not None: raise ValueError('INVALID_TABLE')
            self.in_table = False
        elif tag == 'p' and self.cell is not None:
            self.cell.append(' ')


def review_html(fragment, selected_ids):
    """Syntactic cell text, not browser-rendered visibility or complete-file proof."""
    if type(fragment) is not str or len(fragment.encode('utf-8')) > MAX_TEXT or '\0' in fragment:
        raise ValueError('INVALID_SOURCE')
    parser = _Table(); parser.feed(fragment); parser.close()
    if (parser.count != 1 or parser.in_table or parser.row is not None
            or not parser.rows or parser.rows[0] != ['Ref', 'Driver']):
        raise ValueError('UNIQUE_HEADER_AND_CLOSED_TABLE_REQUIRED')
    if any(len(row) != 2 for row in parser.rows[1:]):
        raise ValueError('TWO_CELL_ROWS_REQUIRED')
    return _select([(r[0], r[1], {'table_row': n})
                    for n, r in enumerate(parser.rows[1:], 2)], selected_ids)
