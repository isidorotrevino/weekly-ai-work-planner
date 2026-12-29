# SPDX-License-Identifier: GPL-3.0-only
"""Export accepted synthetic rehearsal attempts as a local spreadsheet projection."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from uuid import UUID


IDS = ("project", "epic", "task", "attempt", "effect", "artifact")
COLUMNS = (*IDS, "reported_status", "units_consumed", "restart_preserved", "report_sha256")


def project(paths):
    rows = {}
    for path in paths:
        try:
            report = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(report, dict) or report.get("scope") != "fixed synthetic project":
                raise ValueError("expected a fixed synthetic project result")
            for name in IDS:
                value = report.get(name)
                if not isinstance(value, str) or str(UUID(value)) != value:
                    raise ValueError(f"invalid {name} identifier")
            units = report.get("units_consumed")
            if type(units) is not int or units < 0 or report.get("restart_preserved") is not True:
                raise ValueError("invalid accounting or restart evidence")
            canonical = json.dumps(report, sort_keys=True, separators=(",", ":"), allow_nan=False)
            digest = hashlib.sha256(canonical.encode()).hexdigest()
            row = tuple(report[name] for name in IDS) + ("accepted in rehearsal", units, "true", digest)
            attempt = report["attempt"]
            if rows.setdefault(attempt, row) != row:
                raise ValueError(f"conflicting evidence for attempt {attempt}")
        except ValueError as exc:
            raise ValueError(f"{path}: {exc}") from exc

    stream = io.StringIO(newline="")
    writer = csv.writer(stream)
    writer.writerow(COLUMNS)
    writer.writerows(sorted(rows.values()))
    return stream.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reports", nargs="+", type=Path)
    parser.add_argument("--output", required=True, type=Path, help="new CSV file")
    args = parser.parse_args()
    try:
        data = project(args.reports)
        with args.output.open("x", encoding="utf-8", newline="") as output:
            output.write(data)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
