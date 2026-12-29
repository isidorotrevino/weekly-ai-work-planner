# G05 business evidence — synthetic day 2026-12-28

The base day has two charge attempts and one next-day deposit. Reversals and
delivery variants are separate scenarios: a refund example does not reduce
the base settlement, and an absent-file example does not remove the base bank
credit. All amounts are integer euro cents.

| Decision | Evidence for this test day |
|---|---|
| P1 — charge | `SPEC.json`, `moneyzaap.json`, `nmi.json`: one accepted and one declined charge, paired by gateway transaction. |
| P2 — refund and void | `reversals.json`: four refund outcomes and two void outcomes. Only the second refund request follows a preceding reversal. |
| P3 — query | `lookups.json`: accepted, declined, refunded and missing attempts. The lookup returns the snapshot state and leaves the source journal unchanged. |
| C1 — sources | `moneyzaap.json`, `nmi.json`, `bank.json`: three modeled source journals for one business day. |
| C2 — cutoff | `delivery.json`: 09:00 inclusive and 09:15 reevaluation in Madrid; separates empty, missing and late bank deliveries. |
| C3 — matching | Compare merchant/gateway transaction references, then gateway/bank deposit references. The tests omit one side in each direction at the transaction level and omit the bank credit at the settlement level. |

Run `python3 -m unittest testing.D5.test_g05_business_evidence -v` from the
repository root. These tests check fixture consistency and business rules;
they do not call a gateway or query a live merchant system.

The [gateway comparison (PAS1/PAS2)](../../../../docs/design/EP-PAYMENTS-synthetic.md#pay-02--which-gateway-demonstrates-that-behavior)
and [difference classification and follow-up (C4/C5)](../../../../docs/design/EP-RECONCILIATION-synthetic.md#rec-02--classify-differences-and-track-their-resolution)
belong to the earlier synthetic case. No new candidate selection or case
resolution is attributed to the December 28 exports.
