# PCC407 database patch candidate — not installed or admitted

This package prepares the database layer against the inspected Plane column/FK
shape. It is **not a complete installable HTTP/backend integration**. No command
in the test harness reads the user's YAML, connects to Plane/D2, or installs this
migration into an existing database. Keep all six product intents blocked.

## What the candidate changes if later approved

`001_concurrency.sql` is a non-idempotent, transactional administrator migration.
It refuses malformed/duplicate existing external identities, adds byte-comparable
external uniqueness and a managed positive revision, and creates permanent
identity, receipt, transaction-context and outbox tables. A deferred constraint
rejects a pending receipt at commit. Only terminal receipts can be replayed;
new alias operations get their own terminal receipt. Rejections produce no event.

A separate NOLOGIN owner/executor pair isolates protected writes from the old
application role. The proposal transfers database/schema/table ownership and
removes public/application schema creation. Runtime role `plane` retains ordinary
DML but cannot alter protected objects, mint contexts or assume the writer role.
These are **proposed privilege changes**, not actions performed on the server.

Protected roots require a current-transaction context and pending receipt. Native
ORM saves and relation writes share one revision per operation. Keys/receipts are
immutable, deletion becomes a permanent tombstone, and old contexts cannot grant
later writes. All direct issue-FK tables and parent pointers are conservatively
guarded. Multi-root writes may be rejected: no undocumented exception is granted
to activity workers, plugins, bulk operations or the UI.

## Deliberate installation blockers

The installed API is unchanged. Before installation, a reviewed server adapter
must authenticate/authorize current actors, use a separately provisioned writer
connection, validate/rebuild canonical requests, compare the full application
token from `plane_revision_contract` under the database locks, run native domain
validation/defaults on that same connection, and finalize receipts/outbox before
commit. `lock_revision` compares an integer; it is **not** a public token validator
or an authentication boundary. No HTTP route or credentials are provisioned here.

The adapter must lock/version mutable state/project/permission dependencies and
translate protocol rejections for old writers; otherwise old protected writes
would fail with a database error, potentially HTTP 500. Native serializer calls
must not silently use the default connection. Events must use the transactional
outbox and durable consumer deduplication, not pre-commit Celery calls.

Existing correlated rows require an independently reviewed identity backfill;
the migration does not adopt them or invent canonical creation requests. Without
it they remain protected and cannot be mutated through the new registry. Classify
all referencing tables and cover migration/worker/UI paths before activation.
Preserve ledgers/tombstones during withdrawal; blindly restoring unconditional
writes or an old backup can invalidate identity/revision history. No rollback or
cleanup of product data is automatic. This package grants no deployment approval.

## Local verification only

```bash
# Existing local image only; no pull, network, ports or persistent volumes.
PCC407_PG_IMAGE=postgres:16 python3 -m unittest dev.d5.plane_patch.test_postgres -q
# Alternatively, supply existing local server binaries/share; no database URL.
PCC407_PG_BIN=/path/to/bin PCC407_PG_SHARE=/path/to/share python3 -m unittest dev.d5.plane_patch.test_postgres -q
```

The harness owns a temporary cluster/container, fixture-only roles and tables,
and removes it on exit. It uses a private Unix socket, no TCP. Docker's initial
cluster bootstrap also uses its container-internal socket; no service settings on
Plane or D2 are modified. Its minimal fixture preserves the relevant inspected
columns and deferred FK shape, **not all vendor migrations, defaults or routing**.
The current target is PostgreSQL 16.16; local final tests use 16.15. Exact-target
native-backend integration tests remain required before deployment/admission.

Review boundary: migration, isolated harness and their evidence form one coupled
high-risk review unit, exceeding the usual 400-line preference. Keep the tests
with the SQL. Withdrawal removes these candidate files and their status entry;
there is no remote migration or product effect to undo from this delivery.
