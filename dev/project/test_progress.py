# SPDX-License-Identifier: GPL-3.0-only
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from uuid import uuid4

from dev.project.progress import IDS, project


class ProgressTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.a, self.b = (Path(temp.name) / name for name in ("a", "b"))
        self.report = {key: str(uuid4()) for key in IDS}
        self.report.update(scope="fixed synthetic project", units_consumed=8, restart_preserved=True)
        self.a.write_text(json.dumps(self.report))

    def test_replays_and_distinct_attempts(self):
        self.b.write_text(json.dumps(self.report, sort_keys=True))
        self.assertEqual(project([self.a]), project([self.a, self.b]))
        self.b.write_text(json.dumps(dict(self.report, attempt=str(uuid4()))))
        output = project([self.b, self.a])
        self.assertEqual(output, project([self.a, self.b]))
        self.assertEqual(len(list(csv.DictReader(output.splitlines()))), 2)

    def test_conflicting_accounting_rejected(self):
        self.b.write_text(json.dumps(dict(self.report, units_consumed=9)))
        with self.assertRaisesRegex(ValueError, "conflicting evidence"):
            project([self.a, self.b])

    def test_incomplete_report_rejected(self):
        self.b.write_text(json.dumps(dict(self.report, restart_preserved=False)))
        with self.assertRaisesRegex(ValueError, "restart evidence"):
            project([self.a, self.b])
