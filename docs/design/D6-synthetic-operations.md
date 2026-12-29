# D6 — Operating the synthetic planner

The local operator can admit routine work, hold unsafe work, and reconcile a stopped
attempt using the rules below. The drill exercises the existing scheduler, worker
store and integration contracts. It uses a disposable PostgreSQL instance and
in-memory integration fixtures. Its result applies to this test environment.

## What to do when work stops

| What the operator observes | Decision and evidence to retain |
|---|---|
| An ordinary task is ready | Check compatible capability evidence, dependencies, current approvals and a resource-specific budget. Retain the planning decision, its reason and deferrals. Unknown capacity leaves work pending; do not substitute another account or paid provider. |
| A SEV1/SEV2 incident arrives | Replan immediately. Charge the incident against that resource's reserve. Use the 70/20/10 plan/reserve/margin split; only interruptible work at a safe checkpoint may borrow unused incident reserve. Preserve the affected operation, reservation and checkpoint references when preempting. |
| An action is irreversible, has unverified rollback, or is destructive with high impact | Hold for human approval of the specific operation, target, context revision and effects. Record the decision and reason. A changed plan requires a fresh decision; out-of-scope work is denied. A successful simulation is not an approval to change another target. |
| A callback times out after a possible effect | Keep the outcome unknown. Match the attempt, effect key and receipt to the receiver's state before resending. If applied, record it without another send. If absence is established, recheck approval, retry limit, delay and remaining capacity. If evidence conflicts or the outcome remains unknown, keep the operation in review. |
| A worker restarts with history | Inspect its journal and current lease generation. `RECOVERY_REQUIRED` is a hold: restart does not grant a claim or transfer ownership. Continue only from a verified checkpoint with current authorization. Terminal retirement requires an exited process and a retirable decision from the control plane. See the [recovery procedure](../DEVELOPMENT.md#daily-work--trabajo-diario). |
| New receipt evidence contradicts an accepted result | Preserve the historical acceptance and ledger. Open a review against the new evidence, hold affected downstream work and require a current review decision before continuation. Record the independent acceptance separately from the worker callback. |

## Reproduce the drill

From the repository root, with Python 3, Bash, Docker, the cached D4 Maven
dependencies and the [D4 test images](../../testing/D4/run-delivery-tests.sh):

```bash
python3 testing/D6/run-drill.py
```

Each invocation uses a fresh directory under `work/d6/` and an isolated database.
The runner prints the evidence directory immediately. A passing run writes
`result.json` with counts for each required suite. On failure, inspect the test log
and JUnit reports under that run's `work/d4/`; a partial run has no success summary.
Retain the summary with the incident or review record. The raw fixture directory
also contains disposable connection settings and is local only.

## Evidence from 2026-12-28

| Check | Result | What was exercised |
|---|---:|---|
| Capacity scheduler and replanning | 62 passed | Resource budgets, approval freshness, incident shortfall and retry accounting |
| PostgreSQL checkpoint, recovery and review | 60 passed | Checkpoint settlement, stale generation, bounded continuation, independent acceptance and review on new facts |
| In-memory Plane reconciliation and offline integration | 76 passed | Lost response, read before retry, stale approvals, duplicate prevention in the fixture, unknown capacity and replay |

The 198 checks above were run for this drill. Service restart and persistence are
covered separately by the [recorded development lifecycle run](../validation/DEV-ENV-results.md#resultados):
after restart the worker required recovery, and a repeated smoke check preserved
the single attempt, effect and reservation. The drill does not re-run that lifecycle
campaign or measure a live provider's capacity.

The [project rehearsal](../DEVELOPMENT.md#project-rehearsal) also exercised
restart on December 28 with a source-derived task. Its PostgreSQL task retained
its Plane fixture binding and both source revisions. The same worker attempt,
reservation, effect and acceptance artifact remained after restart, with eight
units consumed and no additional journal entry.
