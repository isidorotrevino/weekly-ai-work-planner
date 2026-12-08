# Reviewed first import — development only, not admitted

`requirement_import.prepare` reconstructs the complete candidate from independently
pinned basis/captures/target inputs, then builds an exact private plan. Project
priority and deferral policy must be explicit inputs. The prepared real proposal
uses PAUSED, P2, deferral disabled and no priority override; these remain proposals
until reviewed. No source path supplied by a candidate is opened.

The plan includes three observed capture byte blobs, three documents/revisions,
six DRAFT requirements, seven canonical TEXT source links and six Plane projection
intents. Source B remains an observed fragment. Local bytes do not prove an immutable
remote revision, complete original HTML, external ownership or global profile adoption.

`transaction` requires the exact canonical plan digest supplied by the caller.
A matching hash is an integrity check, **not authority**. The caller must obtain
genuine review and reconstruct again before executing against the dedicated D5
target. No CLI applies private data automatically. The SQL has been exercised only
on synthetic clones; the real private plan and SQL remain unapplied.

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
