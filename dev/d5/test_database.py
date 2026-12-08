# SPDX-License-Identifier: GPL-3.0-only
"""Initialization and private-output safety; no Docker or database needed."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from dev.d5 import database as db


class DatabaseBoundary(unittest.TestCase):
    def test_exact_migration_set_and_hashes(self):
        rows = db.migration_identity()
        self.assertEqual([x['version'] for x in rows], list(range(1, 12)))
        self.assertTrue(all(len(x['sha256']) == 64 for x in rows))

    def test_existing_schema_replay_only_reads(self):
        with patch.object(db, 'sql', side_effect=['t', json.dumps(db.migration_identity())]) as sql:
            self.assertEqual(db.initialize(), 'EXISTING_SCHEMA_HASHES_VERIFIED')
        self.assertEqual(sql.call_count, 2)
        self.assertTrue(all(call.args[0].startswith('SELECT') for call in sql.call_args_list))

    def test_changed_migration_is_not_silently_adopted(self):
        rows = db.migration_identity(); rows[0]['sha256'] = '0' * 64
        with patch.object(db, 'sql', side_effect=['t', json.dumps(rows)]) as sql:
            with self.assertRaisesRegex(ValueError, 'HASH_MISMATCH'): db.initialize()
            self.assertEqual(sql.call_count, 2)

    def test_nonempty_unknown_database_is_not_initialized(self):
        with patch.object(db, 'sql', side_effect=['f', '1']) as sql:
            with self.assertRaisesRegex(ValueError, 'NONEMPTY'): db.initialize()
            self.assertEqual(sql.call_count, 2)

    def test_new_database_initializes_atomically_without_fixtures(self):
        with patch.object(db, 'sql', side_effect=['f', '0', '']) as sql:
            self.assertEqual(db.initialize(), 'D2_V1_TO_V11_INITIALIZED_WITHOUT_FIXTURES')
            script = sql.call_args.args[0]
            self.assertTrue(script.startswith('BEGIN;'))
            self.assertTrue(script.endswith('COMMIT;\n'))
            self.assertEqual(script.count('INSERT INTO d5_setup.migration_history'), 11)
            self.assertIn('NOBYPASSRLS', script)

    def test_world_readable_output_directory_is_rejected_before_connection(self):
        with tempfile.TemporaryDirectory() as name, patch.object(db, 'sql') as sql:
            directory = Path(name); directory.chmod(0o755)
            with self.assertRaisesRegex(ValueError, 'PRIVATE_OUTPUT'):
                db.inspect(directory / 'missing.json', directory / 'out.txt')
            sql.assert_not_called()

    def test_existing_output_is_never_overwritten(self):
        with tempfile.TemporaryDirectory() as name, patch.object(db, 'sql') as sql:
            directory = Path(name); output = directory / 'out.txt'; output.write_text('preserve')
            with self.assertRaisesRegex(ValueError, 'NEW_FILE'):
                db.inspect(directory / 'missing.json', output)
            self.assertEqual(output.read_text(), 'preserve'); sql.assert_not_called()

    def test_inspection_quotes_private_json_and_creates_private_output(self):
        with tempfile.TemporaryDirectory() as name, patch.object(db, 'sql', return_value='private result') as sql:
            directory = Path(name); inputs = directory / 'in.json'; output = directory / 'out.txt'
            inputs.write_text(json.dumps({'sources':[{'value':"a'\\b"}, {}, {}], 'requirements':[{}]*6}))
            with contextlib.redirect_stdout(io.StringIO()): db.inspect(inputs, output)
            self.assertIn("a\\'", sql.call_args.args[0])
            self.assertIn('SET ROLE d5_catalog_reader;', sql.call_args.args[0])
            self.assertEqual(output.stat().st_mode & 0o777, 0o600)
            self.assertEqual(output.read_text(), 'private result')


if __name__ == '__main__': unittest.main()
