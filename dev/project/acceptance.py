# SPDX-License-Identifier: GPL-3.0-only
"""Run the synthetic project acceptance checks and retain a per-run manifest."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from dev.dev import ROOT


def steps():
    yield "d5", ["-m", "dev.project.checked_suite", "testing/D5"], None
    yield "governance", ["testing/D6/run-drill.py"], "Result: "
    yield "regressions", ["-m", "dev.project.checked_suite", "dev/project"], None
    yield "checkout", ["-m", "dev.project.hosted_checkout"], "PASS: "
    yield "reconciliation", ["-m", "dev.project.rec02"], "PASS: "
    yield "rehearsal", ["-m", "dev.project.rehearse"], "PASS: "
    yield "progress", None, None


def write_manifest(directory, manifest):
    pending = directory / "manifest.tmp"
    pending.write_text(json.dumps(manifest, indent=2) + "\n")
    pending.replace(directory / "manifest.json")


def run(directory, checks):
    manifest = {"scope": "local synthetic project", "status": "running", "checks": []}
    for name, args, marker in checks:
        manifest["checks"].append({"name": name, "status": "not run"})
    write_manifest(directory, manifest)
    evidence = {}
    for (name, args, marker), entry in zip(checks, manifest["checks"], strict=True):
        logfile = directory / f"{name}.log"
        entry.update(status="running", log=logfile.name)
        write_manifest(directory, manifest)
        try:
            if name == "progress":
                args = ["-m", "dev.project.progress", evidence["rehearsal"],
                        "--output", str(directory / "progress.csv")]
            with logfile.open("x") as log:
                process = subprocess.run([sys.executable, *args], cwd=ROOT, stdout=log,
                                         stderr=subprocess.STDOUT)
            if name in ("d5", "regressions"):
                lines = logfile.read_text().splitlines()
                if lines and lines[-1].startswith("{"):
                    entry["test_counts"] = json.loads(lines[-1])
                elif process.returncode == 0:
                    raise ValueError("missing test counts")
            process.check_returncode()
            if marker:
                last = logfile.read_text().rstrip().splitlines()[-1:]
                if not last or marker not in last[0]:
                    raise ValueError(f"missing result path after {marker!r}")
                path = Path(last[0].split(marker, 1)[1])
                if path.name != "result.json" or not (ROOT / path).is_file():
                    raise ValueError(f"missing result file: {path}")
                evidence[name] = entry["result"] = str(path)
            elif name == "progress":
                if not (directory / "progress.csv").is_file():
                    raise ValueError("missing progress export")
                entry["result"] = str((directory / "progress.csv").relative_to(ROOT))
        except (ValueError, KeyError, OSError, subprocess.CalledProcessError, KeyboardInterrupt) as exc:
            entry.update(status="failed", error=str(exc) or type(exc).__name__)
            manifest["status"] = "failed"
            write_manifest(directory, manifest)
            return False
        entry["status"] = "passed"
        write_manifest(directory, manifest)
    manifest["status"] = "passed"
    write_manifest(directory, manifest)
    return True


if __name__ == "__main__":
    root = ROOT / "run_data"
    root.mkdir(exist_ok=True)
    directory = Path(tempfile.mkdtemp(prefix="acceptance-", dir=root))
    print(f"Acceptance manifest: {(directory / 'manifest.json').relative_to(ROOT)}", flush=True)
    sys.exit(0 if run(directory, list(steps())) else 1)
