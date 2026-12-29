# SPDX-License-Identifier: GPL-3.0-only
import json
from datetime import datetime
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

    def test_p2_reversal_scenarios_follow_the_original_charge(self):
        packet = json.loads((FIXTURE / "reversals.json").read_text())
        self.assertEqual(packet["business_day"], self.spec["business_day"])
        attempts = {row["attempt"]: row for row in self.merchant["attempts"]}
        observed = []
        for case in packet["scenarios"]:
            charge = attempts[case["attempt"]]
            state = case["initial"]
            if charge["outcome"] == "declined":
                self.assertEqual(state, "pending")
            else:
                self.assertIn(state, ("charged_preclose", "settled"))
            for step in case["steps"]:
                kind = step["request"]
                complete = step["cents"] == charge["amount_cents"]
                observed.append((kind, state, complete))
                allowed = {("refund", "settled", True): "refunded",
                           ("void", "charged_preclose", True): "voided"}
                target = allowed.get((kind, state, complete))
                self.assertEqual(step["outcome"], "accepted" if target else "declined")
                state = target or state
                self.assertEqual(step["after"], state)
        self.assertCountEqual(observed, [
            ("refund", "settled", True), ("refund", "refunded", True),
            ("refund", "settled", False), ("refund", "pending", True),
            ("void", "charged_preclose", True), ("void", "settled", True)])

    def test_p3_lookups_use_attempt_identity_and_snapshot_state(self):
        packet = self.packet("lookups.json")
        self.assertCountEqual(
            [(case["attempt"], case["snapshot"]) for case in packet["cases"]],
            [("SIM-MZ-281", "charge"), ("SIM-MZ-282", "charge"),
             ("SIM-MZ-281", "after_full_refund"), ("SIM-MZ-NOT-FOUND", "charge")],
        )
        reversals = json.loads((FIXTURE / "reversals.json").read_text())
        refunds = {case["attempt"]: step["after"] for case in reversals["scenarios"]
                   for step in case["steps"] if step["request"] == "refund" and step["outcome"] == "accepted"}
        attempts = {row["attempt"]: row for row in self.merchant["attempts"]}
        for case in packet["cases"]:
            row = attempts.get(case["attempt"])
            result = None
            if row:
                state = refunds[row["attempt"]] if case["snapshot"] == "after_full_refund" else row["after"]
                result = {key: row[key] for key in ("order", "amount_cents", "currency", "transaction")}
                result["state"] = state
            self.assertEqual(result, case["result"])
        self.assertEqual(self.merchant, json.loads((FIXTURE / "moneyzaap.json").read_text()))

    def test_c2_delivery_cutoff_and_reevaluation(self):
        packet = self.packet("delivery.json")
        day = "2026-12-29T"
        self.assertEqual(packet["review"], day + "09:00:00+01:00")
        self.assertEqual(packet["reevaluation"], day + "09:15:00+01:00")
        self.assertCountEqual(
            [(case["arrival"], case["rows"]) for case in packet["cases"]],
            [(day + "08:40:00+01:00", 1), (packet["review"], 1), (packet["review"], 0),
             (None, None), (day + "09:10:00+01:00", 1)],
        )
        self.assertEqual(packet["source"], self.bank["origin"])
        for case in packet["cases"]:
            outcomes = []
            for key in ("review", "reevaluation"):
                cutoff = datetime.fromisoformat(packet[key])
                arrival = case["arrival"]
                if arrival is None or datetime.fromisoformat(arrival) > cutoff:
                    outcomes.append("pending_source")
                else:
                    outcomes.append("ready_empty" if case["rows"] == 0 else "ready")
            self.assertEqual(outcomes, case["expected"])

    def test_c3_one_sided_records_survive_matching_at_both_levels(self):
        internal = {row["transaction"] for row in self.merchant["attempts"]}
        external = {row["transaction"] for row in self.gateway["transactions"]}
        self.assertEqual(internal ^ external, set())
        self.assertEqual(internal - (external - {"SIM-NMI-282"}), {"SIM-NMI-282"})
        gateway_only = {row["transaction"] for row in self.gateway["transactions"]
                        if row["outcome"] == "declined"}
        self.assertEqual(external - (internal - gateway_only), {"SIM-NMI-282"})
        deposits = {credit["deposit_reference"] for credit in self.bank["credits"]}
        batches = {self.gateway["settlement"]["deposit_reference"]}
        self.assertEqual(batches ^ deposits, set())
        self.assertEqual(batches - set(), {"SIM-DEPOSIT-28"})

    def packet(self, name):
        data = json.loads((FIXTURE / name).read_text())
        self.assertEqual(data["scope"], "SYNTHETIC_ONLY")
        self.assertEqual(data["business_day"], self.spec["business_day"])
        return data

    def test_pas1_pas2_compare_ten_case_observations(self):
        matrix = self.packet("comparison.json")
        charges = self.merchant["attempts"]
        scenarios = self.packet("reversals.json")["scenarios"]
        steps = [step["outcome"] for case in scenarios for step in case["steps"]]
        queries = self.packet("lookups.json")["cases"]
        expected = dict(zip(("full_refund", "second_refund", "partial_refund", "refund_declined_charge",
                             "void_before_close", "void_after_close"), steps, strict=True))
        expected.update({f"charge_{r['outcome']}": r["outcome"] for r in charges})
        for case in queries:
            if case["result"] is None:
                expected["lookup_missing"] = "not_found"
            else:
                expected["lookup_found"] = "found"
        observations = matrix["observations_by_candidate"]
        self.assertEqual(set(expected), set(observations))
        candidates = matrix["candidates"]
        matches = dict.fromkeys(candidates, 0)
        for key, results in observations.items():
            for name, result in zip(candidates, results, strict=True):
                matches[name] += result == expected[key]
        self.assertEqual(matches, {"Faro de Prueba": 10, "Nube de Prueba": 8, "Río de Prueba": 9})
        self.assertEqual([name for name in candidates if matches[name] == len(expected)],
                         [matrix["simulated_selection"]])
        self.assertFalse(matrix["live_approval"])

    def test_c4_classifies_mixed_variant_without_changing_base(self):
        mixed = self.packet("mixed-day.json")
        transactions = self.gateway["transactions"]
        included = [r for r in transactions if r["transaction"] != mixed["omit_gateway_transaction"]]
        duplicate, = (r for r in included if r["transaction"] == mixed["duplicate_gateway_transaction"])
        variant = included + [duplicate]
        distinct = {json.dumps(row, sort_keys=True) for row in variant}
        self.assertEqual(len(variant) - len(distinct), 1)
        present = {row["transaction"] for row in variant}
        differences = {row["attempt"]: "missing_gateway_record" for row in self.merchant["attempts"]
                       if row["transaction"] not in present}
        authorization = mixed["authorization"]
        self.assertIsNone(authorization["transaction"])
        candidates = {c["transaction"] for c in mixed["authorization_candidates"]
                      if c["order"] == authorization["order"]}
        if len(candidates) > 1:
            differences[authorization["operation"]] = "ambiguous_match"
        batch, credit = self.gateway["settlement"], mixed["bank_credit"]
        for key in ("currency", "deposit_reference"):
            self.assertEqual(batch[key], credit[key])
        if credit["amount_cents"] != batch["net_cents"]:
            differences[batch["batch"]] = "amount_mismatch"
        self.assertEqual(differences, mixed["differences"])
        self.assertCountEqual(differences.values(), ["missing_gateway_record", "ambiguous_match", "amount_mismatch"])

    def test_c5_close_only_after_same_movement_rechecks_to_zero(self):
        mixed = self.packet("mixed-day.json")
        sample = self.packet("follow-up.json")
        opened, resolved = sample["cases"]
        for case in sample["cases"]:
            self.assertEqual(case["category"], mixed["differences"][case["reference"]])
            self.assertLess(datetime.fromisoformat(case["opened"]), datetime.fromisoformat(case["deadline"]))
        self.assertEqual(opened["status"], "open")
        self.assertNotIn("closed", opened)
        self.assertTrue(opened["next_action"])
        self.assertEqual(resolved["status"], "resolved")
        credit = mixed["bank_credit"]
        batch = self.gateway["settlement"]
        self.assertEqual(resolved["original_movement"], credit["movement"])
        self.assertEqual(resolved["original_cents"], credit["amount_cents"])
        self.assertNotEqual(credit["amount_cents"], batch["net_cents"])
        correction, recheck = resolved["correction"], resolved["recheck"]
        for key in ("movement", "deposit_reference", "currency"):
            self.assertEqual(correction[key], credit[key])
        self.assertEqual(correction["amount_cents"] - batch["net_cents"], recheck["difference_cents"])
        self.assertEqual(recheck["difference_cents"], 0)
        self.assertNotEqual(recheck["reviewer"], resolved["owner"])
        self.assertLess(datetime.fromisoformat(recheck["time"]), datetime.fromisoformat(resolved["closed"]))
        remaining = set(mixed["differences"]) - {case["reference"] for case in sample["cases"]}
        self.assertEqual(remaining, set(sample["outside_follow_up_sample"]))
