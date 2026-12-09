# I414 — Candidate 02 repairs identity finalization, scope and privilege tests

**PCC407-DB-CANDIDATE-02 is prepared and locally tested, not installed or admitted.**
It repairs F412-01–03 from [I413](../../../docs/design/D5-I413-PCC407-DB-CANDIDATE-01-REVIEW.md).
All six real intents remain blocked. D5/I122/PJC115-R2/E01–E05 remain unadmitted.
Date: 2026-12-09, Europe/Madrid. [Structured evidence](../../../docs/validation/D5-I414-candidate-02-repairs.json).

## Use the right artifact

[candidate02_concurrency.sql](candidate02_concurrency.sql) is a **replacement
bootstrap migration**, not an upgrade to run after `001_concurrency.sql`. Roles,
namespace and signatures stay compatible with the isolated harness; the SQL
schema gains proof fields/triggers. Neither candidate has been installed on Plane.
The original migration, harness, README and I412/I413 results retain their bytes.
Tests select the new SQL only during their own fixture and restore that selection.

## F412-01: pending claims do not become false permanent identities

`contexts.inserted` records an actual protected INSERT in an AFTER trigger.
A BEFORE trigger or `touched=true` is insufficient: UPDATE of legacy data and
INSERT ON CONFLICT DO NOTHING do not establish creation. An existing-update
context cannot run an INSERT/upsert in place of its conditional update.

A deferred identity constraint re-reads final state. A permanent identity requires
matching workspace/project/external key and lifecycle, its initial request bytes,
a successful 201 creation receipt, the same-transaction INSERT proof, and its
matching outbox payload. The receipt contains the authoritative ID and initial
revision 1. Later tombstone checks preserve the original creation proof.

A new untouched reservation can be cancelled before it ever commits. A terminal
rejection deletes that pending identity/context while retaining its rejection
receipt. A reservation with an effect cannot be cancelled this way; inconsistencies
abort the transaction. Once finalized, identity/receipt and creation-context proof
cannot be erased by the supplied protocol. This does not defend against an
administrator intentionally disabling guards.

The I413 legacy and foreign-namespace traces now commit only their 400 receipt:
zero identity rows, no alias 200 and no unauthorized legacy update. A subsequent
valid creation can use a cancelled key; the old rejection still replays as 400.
An alternate direct terminalization cannot bypass the deferred creation proof.
There is no automatic legacy backfill or adoption.

## F412-02: ordinary restore remains ordinary

The permanent-tombstone condition now applies only to protected resources.
An unprotected soft-delete/restore succeeds and advances its managed revision;
it cannot introduce an external identity through an ordinary write. Protected
resources still reject restoration. Other privilege and identity fences remain.

## F412-03: the privilege oracle detects real grants

The revised test checks `has_table_privilege`, submits a valid receipt payload,
requires authorization SQLSTATE 42501, and commits the same payload as an authorized
positive control. It detects both INSERT-only and SELECT/INSERT privilege mutants.

In the deliberate SELECT/INSERT mutant, a forged row can still be inserted because
the test intentionally grants those rights. The repaired oracle now fails on that
mutant. This is a test-sensitivity check, not an actual grant or bypass in candidate
02. The old test and its historical blind spot remain preserved in candidate 01.

## Additional deferred-FK boundary checked during preparation

An intermediate version allowed a legacy child insert before its parent existed,
then accepted it after another session created that parent as protected. A final
constraint trigger now rechecks live references at commit, locks visible roots
and requires the same-transaction successful protected context. Unknown live
parents fail closed. Existing old references are already gated by the BEFORE guard.

The recheck uses the actual primary key and final row state: removed pending rows
need no parent, and a parent-pointer change is still checked after another update
replaces the tuple. Referencing tables require a primary key; verify the complete
vendor schema before installation. Ordinary unprotected deferred construction and
owned same-transaction child-before-parent creation both pass the local controls.

## Verification and remaining boundary

```bash
PCC407_PG_IMAGE=postgres:16 python3 -m unittest dev.d5.plane_patch.test_candidate02 -q
# Inspect the actual SQL repair without treating it as an upgrade:
git diff --no-index dev/d5/plane_patch/001_concurrency.sql dev/d5/plane_patch/candidate02_concurrency.sql
```

**29 tests pass on local PostgreSQL 16.15**: the 13 original cases are inherited or
strengthened and 16 cases cover repairs and their boundaries. I413 properties run
without expectedFailure in this suite. Subcases and nested oracle calls are not
added to that count. The intermediate FK counterexample failed before hardening
and passes in the final suite. Fixtures use no network/TCP/persistent volumes and
are removed at completion. No Plane/D2/Drive/provider requests occur.

This remains a database candidate, with all [installation blockers](README.md#deliberate-installation-blockers)
carried forward: native HTTP/auth/domain/serializer routing, full application-token
comparison, mutable dependency locks, reviewed backfill, all-writer compatibility,
outbox consumer/retention/capacity and exact-build tests on the target 16.16.
No deployment, schema, role, quota or existing-service configuration changes were
performed. Local repair evidence grants no operational admission or D5 closure.

Review unit: replacement SQL and its executable repair tests are coupled and exceed
400 authored lines. Withdrawal removes candidate-02 SQL/tests/document/evidence and
its status entry; it does not uninstall anything or delete historical artifacts.
