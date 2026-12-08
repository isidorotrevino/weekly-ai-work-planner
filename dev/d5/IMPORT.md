# Reviewed first import — development only, not admitted

`requirement_import.prepare` reconstructs the complete candidate from independently
pinned basis/captures/target inputs, then builds an exact private plan. Project
priority and deferral policy must be explicit inputs. The prepared real proposal
uses PAUSED, P2, deferral disabled and no priority override. The user explicitly
approved that exact private lot in I401; this does not approve any other lot. No source path supplied by a candidate is opened.

The plan includes three observed capture byte blobs, three documents/revisions,
six DRAFT requirements, seven canonical TEXT source links and six Plane projection
intents. Source B remains an observed fragment. Local bytes do not prove an immutable
remote revision, complete original HTML, external ownership or global profile adoption.

`transaction` requires the exact canonical plan digest supplied by the caller.
A matching hash is an integrity check, **not authority**. The caller must obtain
genuine review and reconstruct again before executing against the dedicated D5
target. No CLI applies private data automatically. I399 tested synthetic clones
and a rollback-only real-plan preview. I401 applied the explicitly approved real
lot once, confirmed COMMIT and verified its persisted values in new connections.
Plane remains blocked and D5 remains unadmitted.

The handler serializes schema creation and first import, requires empty project,
source, requirement and binding catalogues, and commits all rows, bytes, blocked
intents and receipt in one transaction. This closed first-import rule avoids
adopting an existing owner or an unrecognized source URI alias; it is deliberately
not a general import/upsert API. Source heads remain NULL; reading/importing a
revision does not silently select it as current. Existing namespaces are not moved.

Identity is `(project_id, proposal_id)`, with the complete plan hash stored separately.
Same identity/hash returns the original receipt; changed payload conflicts. Failed
FK/blob validation rolls back earlier rows and schema setup. After an uncertain
client outcome, query the receipt by exact identity/hash; do not dispatch or retry
blindly. A missing/unavailable lookup does not prove that a commit failed.

The durable projection intents have state BLOCKED_REVIEW. There is no sender,
worker, remote API call, task, operation or quota change in this handler. It is an
administrative development prototype, not a production security boundary. The owner
has DDL authority; SQL access is not handed to workers. Future dispatch/admission
requires its own verified remote conditions and authorization.

```bash
python3 -m unittest dev.d5.test_requirement_import -q
# Requires Docker access and the empty integration database, never run implicitly:
python3 -m dev.d5.run_import_postgres
```

The live runner creates only its own uniquely named synthetic clone, checks eight
transaction/replay/quoting cases and removes that clone in finally. It refuses to
clone a target already containing project/source/requirement data. It does not
write the private candidate into the development target. Removing these files
reverts the prepared handler, not any database or accepted historical milestone.


## Verify the committed lot without replaying it

```bash
python3 -m dev.d5.import_audit --plan PRIVATE_PLAN_JSON --approval PRIVATE_APPROVAL_JSON
python3 -m unittest dev.d5.test_import_audit dev.d5.test_requirement_import dev.d5.test_database -q
```

The audit pins the plan to the separately trusted private approval record, then
uses one REPEATABLE READ READ ONLY snapshot. It compares all six titles/keys and
statuses, seven source links, project controls, source ownership/revision fields,
three stored byte blobs, the durable receipt and six BLOCKED_REVIEW payloads. A
receipt with matching counters alone is insufficient. JSON boolean proof flags
must remain booleans. A missing/changed value fails with private details suppressed;
the audit performs no import or repair. The approval hash is not an authentication
mechanism for an untrusted approval file.

The audit also checks that tasks, operations, resources and physical capacity
records remain absent within this deliberately bounded development scope. It is
not a general multi-project reconciler or a claim that later legitimate changes
are corruption. It requires the already-created import schema. The synthetic live
runner above now refuses this nonempty target; do not reset it to rerun those tests.

I401 retains the original reviewed plan/candidate and stores approval, committed
receipt, full verification and a blocked Plane handoff outside Git. Only sanitized
results are published. Reverting the audit code or documentation does not undo the
approved import; no deletion/reset or compensation is authorized by this change.


## Review the blocked Plane handoff (I402)

[The scoped review](../../docs/design/D5-I402-BLOCKED-PLANE-HANDOFF-REVIEW.md) checks
the private packet against the approved plan, trusted D2-only approval, live
read-only D2 snapshot and independently supplied observed target. The pure
`plane_handoff_review.review` function has no SQL or transport and grants no
permission. The real packet passes with all six intents still BLOCKED_REVIEW.

```bash
python3 -m unittest dev.d5.test_plane_handoff_review dev.d5.test_import_audit testing.D5.test_import_contract -q
```

A matching packet/receipt and six distinct local correlations do not prove remote
uniqueness, conditional writes, fresh permissions or uncertain-outcome recovery.
No remote request, binding, configuration change or unblock is part of I402.


## Prepare remote guarantee verification (I403)

[The verification plan](../../docs/design/D5-I403-PLANE-REMOTE-GUARANTEES-VERIFICATION.md)
and [structured cases](../../testing/D5/PLANE-REMOTE-VERIFICATION-I403.json) specify
RG01–RG05, required evidence and stop conditions. They are inert preparation, with
no runner, transport or attempts. The private binding excludes all six product
identities from future synthetic fixtures. Public v2 documentation is not deployed
capability evidence; the documented concurrent-upsert race needs explicit treatment.
No test or product dispatch authorization is granted by this plan.
