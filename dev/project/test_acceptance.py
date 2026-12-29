# SPDX-License-Identifier: GPL-3.0-only
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from dev.project.acceptance import run


class AcceptanceTest(unittest.TestCase):
    def test_failure_retains_evidence_and_stops_following_steps(self):
        with TemporaryDirectory() as temp:
            directory = Path(temp)
            checks = [("first", ["-c", "print('done')"], None),
                      ("second", ["-c", "raise SystemExit(4)"], None),
                      ("third", ["-c", "print('unexpected')"], None)]
            self.assertFalse(run(directory, checks))
            result = json.loads((directory / "manifest.json").read_text())
            self.assertEqual(result["status"], "failed")
            self.assertEqual([c["status"] for c in result["checks"]], ["passed", "failed", "not run"])
            self.assertEqual((directory / "first.log").read_text().strip(), "done")
            self.assertFalse((directory / "third.log").exists())

    def test_missing_result_fails_even_after_successful_exit(self):
        with TemporaryDirectory() as temp:
            self.assertFalse(run(Path(temp), [("check", ["-c", "pass"], "PASS: ")]))

    def test_discovery_manifest_tracks_run_counts_and_rejects_skips_and_empty_suites(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            for label, body, expected, ran, skipped in (
                ("empty", "", False, 0, 0),
                ("skipped", "self.skipTest('not executed')", False, 1, 1),
                ("complete", "self.assertTrue(True)", True, 1, 0),
            ):
                with self.subTest(label=label):
                    folder = root / label
                    folder.mkdir()
                    if body:
                        (folder / "test_example.py").write_text(
                            "import unittest\nclass Example(unittest.TestCase):\n"
                            f"    def test_example(self):\n        {body}\n")
                    checks = [("regressions", ["-m", "dev.project.checked_suite", str(folder)], None)]
                    self.assertEqual(run(folder, checks), expected)
                    manifest = json.loads((folder / "manifest.json").read_text())
                    self.assertEqual(manifest["checks"][0]["test_counts"], {"tests_run": ran, "skipped": skipped})
