# SPDX-License-Identifier: GPL-3.0-only
"""Offline vectors for snapshot identity, relation sets and strict JSON."""
from copy import deepcopy
import unittest
from dev.d5.plane_revision_contract import canonical, parse_request_json, token


def uid(n):
    return f'00000000-0000-4000-8000-{n:012d}'


def fields():
    return dict(name='Synthetic', description_html='<p>A &amp; B</p>', state=uid(4),
                priority='none', parent=None, type=None, start_date=None,
                target_date=None, labels=[uid(5), uid(6)],
                assignees=[uid(7), uid(8)], archived=False, deleted=False)


def make(value=None, **kw):
    args = dict(workspace=uid(1), project=uid(2), remote_id=uid(3),
                revision=7, fields=fields() if value is None else value)
    args.update(kw)
    return token(**args)


class RevisionContract(unittest.TestCase):
    def test_pinned_protocol_vector(self):
        self.assertEqual(make(), 'pcc407-02.'
                         '4341419b9d15e5a945b9ce898ccda93db760354890e7dc91f01b7526fbb8aff7')

    def test_set_enumeration_is_stable_without_mutating_snapshot(self):
        value = fields()
        value['labels'].reverse()
        value['assignees'].reverse()
        before = deepcopy(value)
        self.assertEqual(make(), make(value))
        self.assertEqual(value, before)

    def test_namespace_resource_and_revision_change_token(self):
        for change in [dict(workspace=uid(9)), dict(project=uid(9)),
                       dict(remote_id=uid(9)), dict(revision=8)]:
            with self.subTest(change=change):
                self.assertNotEqual(make(), make(**change))

    def test_every_projected_field_affects_token(self):
        changes = dict(name='Changed', description_html='<p>Changed</p>',
                       state=uid(9), priority='high', parent=uid(9), type=uid(9),
                       start_date='2026-12-09', target_date='2026-12-10',
                       labels=[uid(9)], assignees=[uid(9)], archived=True, deleted=True)
        for key, value in changes.items():
            with self.subTest(field=key):
                changed = fields()
                changed[key] = value
                self.assertNotEqual(make(), make(changed))

    def test_unknown_missing_duplicate_and_wrong_type_fields_rejected(self):
        variants = [dict(fields(), extra='x'), dict(fields(), labels=[uid(5), uid(5)]),
                    dict(fields(), deleted=0), dict(fields(), start_date='20261209'),
                    dict(fields(), name=3), dict(fields(), parent='not-a-uuid')]
        missing = fields()
        del missing['state']
        variants.append(missing)
        for value in variants:
            with self.subTest(value=value):
                with self.assertRaises((ValueError, TypeError)):
                    make(value)
        for revision in [0, -1, True, 9223372036854775808]:
            with self.assertRaises(ValueError):
                make(revision=revision)

    def test_request_canonicalization_does_not_reorder_lists_or_rewrite_html(self):
        self.assertNotEqual(canonical([1, 2]), canonical([2, 1]))
        self.assertNotEqual(canonical('<p>A &amp; B</p>'), canonical('<p>A & B</p>'))
        self.assertEqual(canonical({'b': 1, 'a': 'ñ'}), b'{"a":"\xc3\xb1","b":1}')

    def test_ambiguous_or_unsupported_json_is_rejected(self):
        for raw in ['{"x":1,"x":2}', '{"x":{"y":1,"y":2}}',
                    '{"x":1.0}', '{"x":NaN}', '{"x":Infinity}', '"\\ud800"']:
            with self.subTest(raw=raw):
                with self.assertRaises((ValueError, UnicodeError)):
                    parse_request_json(raw)
        self.assertEqual(parse_request_json('{"extra":"domain rejection later"}'),
                         {'extra': 'domain rejection later'})
        with self.assertRaises((ValueError, UnicodeError)):
            parse_request_json('{"x":1}'.encode('utf-16'))


if __name__ == '__main__':
    unittest.main()
