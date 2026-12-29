# SPDX-License-Identifier: GPL-3.0-only
"""Offline replay of I386 public-source fidelity and provenance boundaries."""
import hashlib
import json
import subprocess
from pathlib import Path
import unittest
from testing.D5.litellm_validation import classify_extraction

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / 'docs/validation/D5-I386-project-sample-results.json'


class ProjectSamples(unittest.TestCase):
    def setUp(self):
        self.results = json.loads(RESULTS.read_text())
        self.fixtures = {}
        for entry in self.results['fixtures']:
            path = ROOT / entry['path']
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), entry['sha256'])
            self.fixtures[entry['id']] = json.loads(path.read_text())

    def test_pins_match_real_source_and_contiguous_excerpt(self):
        base_commit = self.results['base_commit']
        for value in self.fixtures.values():
            with self.subTest(sample=value['id']):
                rel_path = value['source_path']
                source_bytes = subprocess.check_output(
                    ['git', 'show', f'{base_commit}:{rel_path}'], cwd=ROOT)
                self.assertEqual(hashlib.sha256(source_bytes).hexdigest(),
                                 value['source_file_sha256'])
                excerpt = value['source_excerpt']
                self.assertIn(excerpt, source_bytes.decode('utf-8'))
                self.assertEqual(hashlib.sha256(excerpt.encode()).hexdigest(),
                                 value['excerpt_sha256'])
                self.assertIn(excerpt, value['prompt'])
                self.assertEqual(value['source_kind'],
                                 'PUBLIC_REPOSITORY_EXCERPT_NOT_DRIVE')

    def test_table_expected_comes_from_obligation_column_not_model(self):
        for key in ['i386-project-gap-table', 'i386-project-gap-table-with-header']:
            fixture = self.fixtures[key]
            rows = [line.split('|') for line in fixture['source_excerpt'].splitlines()
                    if line.startswith(('| G01 |', '| G02 |', '| G03 |'))]
            expected = [{'source_id':r[1].strip(), 'kind':'GAP',
                         'obligation':r[2].strip(), 'depends_on':None} for r in rows]
            self.assertEqual(fixture['expected'], {'items':expected, 'quota_tokens':None})

    def test_failed_context_stays_failed_and_restored_header_passes(self):
        outcomes = [classify_extraction(record, self.fixtures[record['fixture_id']]['expected'])
                    for record in self.results['observations']]
        self.assertEqual(outcomes, ['FAIL', 'PASS', 'PASS'])
        self.assertEqual(outcomes, [r['verdict'] for r in self.results['observations']])

    def test_narrative_commands_do_not_become_items(self):
        fixture = self.fixtures['i386-project-narrative-with-commands']
        self.assertIn('python3 dev/dev.py up', fixture['source_excerpt'])
        self.assertEqual(fixture['expected'], {'items':[], 'quota_tokens':None})

    def test_no_drive_capture_plane_write_or_admission_is_inferred(self):
        self.assertFalse(self.results['discovery']['drive_document_captured'])
        self.assertEqual(self.results['discovery']['plane_api_requests'], 0)
        for key in ['D2_writes', 'Plane_writes', 'D5_closed', 'PJC115_R2_enabled',
                    'quota_changes', 'service_configuration_changes']:
            self.assertIs(self.results['effects'][key], False)
