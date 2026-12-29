# SPDX-License-Identifier: GPL-3.0-only
"""Execute the fixed REC-02 classification on a one-operation synthetic worker."""
from collections import Counter
from datetime import datetime
import json
from pathlib import Path
import sqlite3
import tempfile

from dev.dev import ROOT
from source_ingest.offline import evaluate_route


DAY = "2026-12-15"
WINDOW = "REC-02 rehearsal 2026-12-16 15:00–15:15 Europe/Madrid"
START = int(datetime.fromisoformat("2026-12-16T15:00:00+01:00").timestamp())
END = START + 15 * 60
RESOURCE = "local-rec02-fixture"


def classify_mixed_day():
    # Each tuple is (transaction reference, order, operation type). Two distinct
    # authorization candidates are ambiguous; two identical charge rows are not.
    transactions = [
        ("SIM-NMI-501", "SIM-ORD-101", "charge"),
        ("SIM-NMI-501", "SIM-ORD-101", "charge"),
        ("SIM-NMI-AUT-501", "SIM-ORD-101", "authorization"),
        ("SIM-NMI-AUT-502", "SIM-ORD-101", "authorization"),
    ]
    distinct = set(transactions)
    operations = [
        ("SIM-MZ-OP-101", "SIM-ORD-101", "charge", "SIM-NMI-501"),
        ("SIM-MZ-OP-102", "SIM-ORD-102", "charge", "SIM-NMI-502"),
        ("SIM-MZ-AUT-101", "SIM-ORD-101", "authorization", None),
    ]
    differences = []
    for operation, order, kind, reference in operations:
        candidates = [r for r in distinct if r[1:] == (order, kind) and
                      (reference is None or r[0] == reference)]
        if not candidates:
            differences.append([operation, "Missing record"])
        elif len(candidates) > 1:
            differences.append([operation, "Ambiguous match"])

    settlement = ("SIM-LOTE-15", "SIM-ABONO-15", "EUR", 9800)
    deposit = ("SIM-MOV-801", "SIM-ABONO-15", "EUR", 9700)
    if settlement[1:3] != deposit[1:3]:
        raise ValueError("The fixed settlement and deposit are not comparable")
    if settlement[3] != deposit[3]:
        differences.append([settlement[0], "Amount mismatch"])
    return {"day": DAY, "differences": differences,
            "counts": dict(Counter(category for _, category in differences)),
            "exact_duplicates_excluded": len(transactions) - len(distinct)}


def dispatch(db, known, now):
    """Reserve and complete one local computation atomically, or return its receipt."""
    db.execute("BEGIN IMMEDIATE")
    with db:
        prior = db.execute("SELECT result FROM receipt WHERE task='REC-02'").fetchone()
        if prior:
            return {"status": "REPLAY", "result": json.loads(prior[0])}
        remaining, = db.execute("SELECT remaining FROM capacity WHERE resource=?", (RESOURCE,)).fetchone()
        quota = {"state": "KNOWN" if known else "UNKNOWN", "dimension": "OPERATIONS",
                 "window": WINDOW, "remaining": remaining if known else None,
                 "observed_at": START, "expires_at": END}
        card = {"schema": "d5.offline-provider.v1", "release": "fixture-v1", "provider_id": RESOURCE,
                "online": True, "capabilities": ["classify"], "permission": "SYNTHETIC_GRANTED",
                "quota": quota}
        route = evaluate_route(card, capability="classify", dimension="OPERATIONS", window=WINDOW, now=now)
        if route["result"] != "SIMULATED_ELIGIBLE":
            return {"status": route["result"], "operations_started": 0}
        result = classify_mixed_day()
        db.execute("UPDATE capacity SET remaining=remaining-1 WHERE resource=?", (RESOURCE,))
        db.execute("INSERT INTO receipt VALUES ('REC-02', ?)", (json.dumps(result),))
        return {"status": "EXECUTED_LOCAL_FIXTURE", "result": result}


def rehearse(directory):
    path = directory / "ledger.sqlite"
    with sqlite3.connect(path) as db:
        db.executescript("""
            CREATE TABLE capacity(resource TEXT PRIMARY KEY, remaining INTEGER NOT NULL CHECK(remaining>=0));
            CREATE TABLE receipt(task TEXT PRIMARY KEY, result TEXT NOT NULL);
        """)
        db.execute("INSERT INTO capacity VALUES (?,1)", (RESOURCE,))
        db.commit()
        held = dispatch(db, False, START)
        expired = dispatch(db, True, END)
        before = db.execute("SELECT remaining, (SELECT count(*) FROM receipt) FROM capacity").fetchone()
        if held["status"] != "BLOCKED_QUOTA_UNKNOWN" or expired["status"] != "BLOCKED_QUOTA_STALE" or before != (1, 0):
            raise RuntimeError("Unknown or expired observation failed to hold the operation")
        done = dispatch(db, True, START + 60)
    db.close()
    with sqlite3.connect(path) as db:
        replay = dispatch(db, True, START + 120)
        after = db.execute("SELECT remaining, (SELECT count(*) FROM receipt) FROM capacity").fetchone()
    db.close()
    expected = [["SIM-MZ-OP-102", "Missing record"], ["SIM-MZ-AUT-101", "Ambiguous match"],
                ["SIM-LOTE-15", "Amount mismatch"]]
    if (done["status"] != "EXECUTED_LOCAL_FIXTURE" or done["result"]["differences"] != expected
            or done["result"]["exact_duplicates_excluded"] != 1
            or replay != {"status": "REPLAY", "result": done["result"]} or after != (0, 1)):
        raise RuntimeError("Classification, replay or local capacity accounting failed")
    return {"task": "REC-02", "scope": "synthetic local computation", "resource": RESOURCE,
            "capacity_source": "one-operation disposable fixture ledger", "capacity_unit": "OPERATIONS",
            "window": WINDOW, "observed_at": START, "expires_at": END, "unknown_control": held,
            "expired_control": expired, "execution": done, "replay": replay["status"],
            "receipts": after[1], "remaining_local_units": after[0], "provider_calls": 0}


if __name__ == "__main__":
    root = ROOT / "run_data"
    root.mkdir(exist_ok=True)
    directory = Path(tempfile.mkdtemp(prefix="rec02-", dir=root))
    result = directory / "result.json"
    result.write_text(json.dumps(rehearse(directory), indent=2) + "\n")
    print("PASS:", result.relative_to(ROOT))
