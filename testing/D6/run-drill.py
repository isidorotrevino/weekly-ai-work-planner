# SPDX-License-Identifier: GPL-3.0-only
"""Run synthetic governance checks, retaining evidence separately from D4 campaigns."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[2]
JAVA_SUITES = (
    "CapacitySchedulerTest", "ReplanPolicyTest", "RecoveryStoreTest",
    "CheckpointStoreTest", "ReviewStoreTest",
)


def main():
    os.chdir(ROOT)
    evidence = ROOT / "work/d6"
    evidence.mkdir(parents=True, exist_ok=True)
    run = Path(tempfile.mkdtemp(prefix="drill-", dir=evidence))
    print(f"Drill evidence: {run.relative_to(ROOT)}", flush=True)

    # Give the existing disposable runner its own work/ and latest-run pointer.
    # It snapshots these sources before building; Maven output stays in the drill.
    for source in [*ROOT.glob("migrations*"), ROOT / "pom.xml", ROOT / "scheduler-core",
                   ROOT / "scheduler-postgres", ROOT / "worker-control-plane",
                   ROOT / "worker-runtime", ROOT / "testing"]:
        (run / source.name).symlink_to(source)

    env = dict(os.environ, D4_OFFLINE="1", D4_RUN_KIND="delivery",
               D4_MAVEN_CACHE=os.environ.get("D4_MAVEN_CACHE", str(ROOT / "work/d4/m2")),
               D4_TESTS=",".join(JAVA_SUITES))
    subprocess.run(["bash", str(run / "testing/D4/run-delivery-tests.sh")], env=env, check=True)
    pointer = run / "work/d4/latest-delivery-success.txt"
    snapshot = pointer.parent / pointer.read_text().strip() / "source"
    counts = {}
    for report in snapshot.glob("**/target/surefire-reports/TEST-*.xml"):
        suite = ET.parse(report).getroot()
        name = suite.attrib["name"].split(".")[-1]
        if name in JAVA_SUITES:
            count = int(suite.attrib["tests"])
            if name in counts or not count or any(int(suite.attrib[key]) for key in ("errors", "failures", "skipped")):
                raise RuntimeError(f"Incomplete or duplicated test suite: {name}")
            counts[name] = count
    if set(counts) != set(JAVA_SUITES):
        raise RuntimeError(f"Missing test suites: {set(JAVA_SUITES) - counts.keys()}")

    for module in ("test_plane_reconciliation", "test_offline_integration"):
        tests = unittest.defaultTestLoader.loadTestsFromName(f"testing.D5.{module}")
        result = unittest.TextTestRunner().run(tests)
        if not result.wasSuccessful() or result.skipped or not result.testsRun:
            raise RuntimeError(f"Incomplete integration suite: {module}")
        counts[module] = result.testsRun
    summary = {"scope": "local synthetic governance drill", "passed": counts}
    (run / "result.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(f"{sum(counts.values())} tests passed. Result: {(run / 'result.json').relative_to(ROOT)}")


if __name__ == "__main__":
    import sys

    sys.path.insert(0, str(ROOT))
    main()
