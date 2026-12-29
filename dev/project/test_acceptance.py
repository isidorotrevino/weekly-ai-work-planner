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
