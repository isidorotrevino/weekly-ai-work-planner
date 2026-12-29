# EP-PAYMENTS — Payment operations and gateway comparison

**Synthetic decision:** Faro de Prueba met the required behavior in all ten
comparison cases. The payment contract below defines those cases independently
of the gateway. Both tasks trace to requirements `A:1` and `B:1`. All amounts,
accounts and references are test fixtures.

## PAY-01 — What happens to the payment?

The fixture processes attempts on behalf of Med Access for beneficiary account
`SIM-COMERCIO-MED-01`. An **attempt outcome** and a **payment state** answer
different questions: a rejected attempt is recorded, but the payment remains
pending. The examples below are separate scenarios unless a prior step is named.

| Operation and purpose | Starting condition and request | Expected outcome and resulting payment state |
|---|---|---|
| Charge — collect an amount due | Pending; submit EUR 100.00 (`SIM-MZ-101`) | Accepted (`SIM-NMI-501`); payment becomes `COBRADO`. |
| Charge | Pending; submit EUR 45.00 (`SIM-MZ-102`) | Rejected (`SIM-NMI-502`); payment remains `PENDIENTE`. |
| Refund — return settled funds | Settled EUR 100.00 charge; request EUR 100.00 | Accepted; `COBRADO_LIQUIDADO` → `REEMBOLSADO`. |
| Refund | Same starting condition; request only EUR 30.00 | Rejected; payment remains `COBRADO_LIQUIDADO`. |
| Refund | Repeat the full refund after the successful refund | Rejected; payment remains `REEMBOLSADO`. |
| Refund | Request EUR 45.00 against the rejected charge | Rejected; payment remains `PENDIENTE`. |
| Void — cancel before settlement | Charged, batch still open; request void | Accepted; `COBRADO_PRELIQUIDACION` → `ANULADO`. |
| Void | Charged, batch closed and settled; request void | Rejected; payment remains `COBRADO_LIQUIDADO`. |
| Query — look up an attempt | Query existing attempt `SIM-MZ-101` | Found; return state, order, amount, currency and gateway reference. A lookup after the refund returns `REEMBOLSADO`. Neither lookup changes state. |
| Query | Query nonexistent attempt `SIM-MZ-AUSENTE` | Not found; return no payment data and create no record. |

A lookup of `SIM-MZ-102` also returns **found**, with state `PENDIENTE`: a
rejected attempt is different from a missing attempt. Full-only refunds and
the batch-close void boundary are decisions for this fixture. Whether a future
live contract allows partial refunds or other reversal windows remains open.

## PAY-02 — Which gateway demonstrates that behavior?

Copy this blank matrix for each candidate. Start each row as **unknown**.
Mark it **supported** only when a referenced result matches every required
case, including the expected rejections. Mark it **unsupported** when there is
affirmative evidence of a gap. A claim with no evidence reference stays unknown.

| Candidate | Operation | Required PAY-01 cases | Status | Evidence reference(s) | Outstanding question |
|---|---|---|---|---|---|
| — | Charge | Accepted; rejected | Unknown | — | — |
| — | Refund | Full; partial; repeated full; rejected charge | Unknown | — | — |
| — | Void | Before and after batch close | Unknown | — | — |
| — | Query | Found; missing; verify no state change | Unknown | — | — |

### Worked comparison

| Fictional candidate | Charge | Refund | Void | Query | Decision |
|---|---|---|---|---|---|
| Faro de Prueba | Supported | Supported | Supported | Supported | 10/10 cases evidenced; selected in the synthetic PAS2 decision. |
| Nube de Prueba | Supported | Supported | Unsupported | Supported | 8/10; neither the pre-close nor the post-close void case is covered. |
| Río de Prueba | Supported | Supported | Supported | Unknown | 9/10; lookup of a missing attempt has no evidence. |

Evidence: the **16 December 2026** synthetic PAS1 matrix maps charge to
`SIM-NMI-501` and `SIM-NMI-502`, refund to `SIM-MZ-101` and `SIM-MZ-102`,
void to the two batch states of `SIM-MZ-101`, and query to `SIM-MZ-101` and
`SIM-MZ-AUSENTE`. PAS2 records the evidence and
gaps by candidate. For a new evaluation, record the selection separately from
the matrix, or record the blocking case, its owner and a review date. The real
gateway choice remains open.
