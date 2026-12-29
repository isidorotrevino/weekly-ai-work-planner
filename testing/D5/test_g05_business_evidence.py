# SPDX-License-Identifier: GPL-3.0-only
import json
from pathlib import Path
import unittest


FIXTURE = Path(__file__).parent / "fixtures" / "g05-business"


class BusinessEvidenceTest(unittest.TestCase):
    def setUp(self):
        self.spec, self.merchant, self.gateway, self.bank = (
            json.loads((FIXTURE / name).read_text())
            for name in ("SPEC.json", "moneyzaap.json", "nmi.json", "bank.json")
        )

    def test_p1_pairs_both_charge_outcomes(self):
        attempts = self.merchant["attempts"]
        gateway_rows = self.gateway["transactions"]
        self.assertCountEqual([row["outcome"] for row in attempts], ["accepted", "declined"])
        self.assertCountEqual([row["transaction"] for row in attempts],
                              [row["transaction"] for row in gateway_rows])
        for attempt in attempts:
            matches = [r for r in gateway_rows if r["transaction"] == attempt["transaction"]]
            self.assertEqual(len(matches), 1)
            for field in ("order", "amount_cents", "currency", "outcome", "reason"):
                self.assertEqual(attempt[field], matches[0][field])
            self.assertEqual(attempt["currency"], self.spec["currency"])
            self.assertEqual(attempt["before"], self.spec["initial_payment_state"])
            self.assertEqual(attempt["after"], self.spec["resulting_payment_state"][attempt["outcome"]])
            self.assertEqual(bool(attempt["reason"]), attempt["outcome"] == "declined")

    def test_c1_links_three_modeled_origins_and_net_deposit(self):
        sources = (self.merchant, self.gateway, self.bank)
        self.assertEqual(len({s["origin"] for s in sources}), 3)
        for doc in (self.spec, *sources):
            self.assertEqual(doc["scope"], "SYNTHETIC_ONLY")
            self.assertEqual(doc["business_day"], self.spec["business_day"])
            self.assertEqual(doc["beneficiary"], self.spec["beneficiary"])
        batch = self.gateway["settlement"]
        gross = 0
        for row in self.gateway["transactions"]:
            if row["outcome"] == "accepted":
                self.assertEqual(row["batch"], batch["batch"])
                self.assertEqual(row["currency"], batch["currency"])
                gross += row["amount_cents"]
            else:
                self.assertIsNone(row["batch"])
        self.assertEqual(gross, batch["gross_cents"])
        self.assertEqual(gross - batch["fee_cents"], batch["net_cents"])
        credit, = self.bank["credits"]
        self.assertEqual(credit["deposit_reference"], batch["deposit_reference"])
        self.assertEqual((credit["amount_cents"], credit["currency"]), (batch["net_cents"], batch["currency"]))
        self.assertEqual(credit["posting_date"], "2026-12-29")
