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
| PAS1 — gateway evidence | `comparison.json`: each row is a required case; the three columns are modeled observations for fictional candidates. `unsupported` denotes a known gap; `null` denotes missing evidence. |
| PAS2 — selection | Only Faro de Prueba matches all ten expected results. The modeled selection authorizes no live gateway. |
| C4 — classified differences | `mixed-day.json`: one missing gateway record, one ambiguous authorization and one €1.00 shortfall. One exact duplicate is excluded. The base exports remain intact. |
| C5 — follow-up | `follow-up.json`: the missing record stays open; a correction for the same bank movement goes from €121.00 to €122.00 and is independently rechecked before closure. The ambiguous match has no follow-up disposition. |

Run `python3 -m unittest testing.D5.test_g05_business_evidence -v` from the
repository root. These tests check fixture consistency and business rules;
they do not call a gateway or query a live merchant system.

The [gateway comparison](../../../../docs/design/EP-PAYMENTS-synthetic.md) and
[difference follow-up rules](../../../../docs/design/EP-RECONCILIATION-synthetic.md)
define the business expectations. The December 28 candidate observations and
mixed-day records are separate modeled scenarios, not findings about live
providers or changes to the earlier December 15 case.
