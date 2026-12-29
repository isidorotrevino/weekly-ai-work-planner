# EP-RECONCILIATION — Daily settlement reconciliation

A day is **ready to evaluate** when all three inputs have arrived, including
confirmed empty deliveries. Its **classification is complete** when every
detected difference has a category. An individual difference may still need
follow-up after classification is complete. These rules and examples apply to
the synthetic business day of 15 December 2026. REC-01 and REC-02 both trace
to `A:3` and `B:3`.

## REC-01 — Inputs, cutoff and matching

| Independent source | What it establishes | Matching reference |
|---|---|---|
| MoneyZaap internal operations register | Attempt, order, individual operation, result, amount and currency | Link each operation to its NMI transaction. An authorization and a charge may share an order. |
| NMI original operations and settlement report | Gateway result and membership in a settlement batch; batch net | Match the operation by transaction reference. Match the batch to the deposit by settlement reference and compare net amounts. NMI detail and settlement are one source. |
| Depositary bank statement | Posted deposit, net amount, currency and posting date | Link the bank movement to the NMI batch. The bank does not supply a row for each payment attempt. |

The fixture checks the origin of all three source pairs. The business window
is midnight to midnight in `Europe/Madrid`, excluding the ending midnight.
Review is at **09:00 inclusive** on 16 December, with reevaluation at **09:15**.
The bank posted `SIM-MOV-801` on 16 December. Its settlement reference links it
to the 15 December batch; the one-day lag does not create a missing deposit.

Use the **union of keys at each matching level**: first MoneyZaap operations and
NMI transactions, then NMI batches and bank deposits. An inner join would hide
one-sided records; a three-way join by order would incorrectly require the bank
to identify individual attempts. Compare like amounts in the same currency.

| Worked case | Expected result |
|---|---|
| `SIM-MZ-OP-101` links to `SIM-NMI-501`; `SIM-LOTE-15` links to `SIM-MOV-801` for EUR 98.00 net | Both links match. The base day has zero differences. |
| `SIM-MZ-OP-102` appears only in MoneyZaap; expected `SIM-NMI-502` is absent from a delivered NMI report | Retain the operation and report one missing NMI record. |
| The NMI batch exists, but the **delivered** bank file contains no matching deposit | Report one missing bank movement for the batch, even when the file has zero rows. |
| No bank file by 09:00 | Day pending. Do not report every batch as missing a deposit. If the file arrives at 09:10, evaluate the same business day at 09:15. |
| Bank file arrives at exactly 09:00 | Available for the first review. A confirmed zero-row file is also available. |

## REC-02 — Classify differences and track their resolution

Count **once per business day, operation or batch reference, and category**.
Exclude exact duplicate rows from the count. Two distinct candidate matches
are ambiguous; do not choose one merely because they share an order or amount.
For comparable amounts, use integer cents in the same currency, with zero tolerance.

| Mixed-day reference | Inputs and observation | Category | Follow-up at the recorded review |
|---|---|---|---|
| `SIM-MZ-OP-102` | MoneyZaap has the operation; NMI lacks the expected transaction | Missing record | **Open** (`SIM-C5-ABI-01`). Reconciliation owns the case; obtain and compare the NMI record. Escalate to the reconciliation lead if evidence is still missing at 17:00 Madrid time on 17 December. |
| `SIM-LOTE-15` | NMI net 9,800 cents; bank deposit 9,700 cents | Amount mismatch | **Resolved** (`SIM-C5-RES-01`). Settlement obtained a corrected statement for the same movement. An independent recheck found 9,800 cents on both sides before closure. |
| `SIM-MZ-AUT-101` | MoneyZaap authorization has no NMI reference and two distinct NMI candidates fit | Ambiguous match | Outside the two-case follow-up sample. No resolution recorded. |

**Mixed-day result:** 1 missing + 1 mismatch + 1 ambiguous = **3 classified
differences**. One exact duplicate was excluded. The zero-difference base day
and this mixed day both have complete classifications. In a separate control,
an additional uncategorized difference leaves the day pending: report **3
classified + 1 unclassified**, not “3 complete.”

Preserve the original difference when its follow-up changes. Record the owner,
deadline, evidence reference and next action on opening; record the correction,
recheck, reviewer and closure time on resolution. For the amount case the
correction was `SIM-C5-BANCO-CORR-01` and the zero-balance recheck was
`SIM-C5-RECRUCE-01`. Closure without a recheck, or with a remaining discrepancy,
was rejected in both negative controls.

**Evidence basis:** the local synthetic C1–C5 records of 16 December 2026.
These requirements describe the test cases; the separate capacity decision for
dispatching REC-02 remains `PENDIENTE_CAPACIDAD` (zero operations started).

## Execute REC-02 with a known test budget

`python3 -m dev.project.rec02` runs a separate, local-only scenario with a
disposable one-operation budget. The unknown and expired observation controls
must leave the ledger untouched. With a current observation, the local worker
classifies the mixed day, excludes one exact duplicate, consumes the single
unit and writes a receipt. Reopening the ledger and replaying REC-02 must
return the same three differences without spending another unit. The command
prints the path to its `result.json`. The budget belongs to the test worker;
it does not measure LiteLLM availability.
