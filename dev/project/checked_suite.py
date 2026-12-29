# SPDX-License-Identifier: GPL-3.0-only
"""Discover an acceptance suite and report how many tests actually ran."""
import json
import sys
import unittest


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.discover(sys.argv[1])
    result = unittest.TextTestRunner(verbosity=0).run(suite)
    print(json.dumps({"tests_run": result.testsRun, "skipped": len(result.skipped)}))
    sys.exit(0 if result.testsRun and not result.skipped and result.wasSuccessful() else 1)
