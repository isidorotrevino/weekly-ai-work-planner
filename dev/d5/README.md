# D5 integration database

Dedicated PostgreSQL development target requested by the user. This is separate
from historical audit databases and `run_data/local/`; it is not production or
D5 admission. Existing provider configuration and quotas are untouched.

```bash
python3 dev/d5/database.py up
python3 dev/d5/database.py status
python3 dev/d5/database.py verify
```

`up` starts only Compose project `wap-d5-integration`, applies exactly D2 V1–V11
atomically to its empty database, and records each source SHA-256 in
`d5_setup.migration_history`. This is a dedicated initializer, not Flyway. No
fixtures, project, source, requirement, resource, account or operation is seeded.
Repeated `up` verifies all recorded hashes and does not replay SQL. It refuses
unknown nonempty schemas and hash drift; there is no automatic upgrade/reset.

The local image is pinned by digest with `pull_policy: never`. PostgreSQL 18 uses
its own named volume mounted at `/var/lib/postgresql`, as described in the
[official image documentation](https://hub.docker.com/_/postgres). The container
has network mode `none` and publishes no ports. Access uses Docker exec and the
local Unix socket. The generated owner password stays in ignored
`work/d5-integration/`, directory mode 0700, file mode 0600; it is not a command
argument or environment secret. Docker authority remains administrative authority:
this is not isolation from the host administrator or a production login design.

`verify` checks six catalogue tables and six relevant validated constraints with
`d5_catalog_reader`, a NOLOGIN role with SELECT only on those tables. It checks
RLS/visibility, denies a trial INSERT and rolls back, then reads zero/nonzero
business counters as owner. It returns evidence, not an admission verdict. Review
constraint definitions, not only names. Existing rows are not automatically errors
or proof that this candidate has been imported.

For the exact I395 private input JSON, use `inspect --inputs PRIVATE_JSON
--output NEW_PRIVATE_OUTPUT`. The output directory must already be private (0700)
and the output must not exist; its mode is 0600. It runs the prepared I395
transaction under the reader. Do not commit inputs or results. A timeout/error
means incomplete evidence, never verified absence. The snapshot does not guard a
future write: an apply handler must recheck inside its own atomic transaction.

```bash
python3 -m unittest dev.d5.test_database -q
```

Stop without deleting data using `docker compose --project-name
wap-d5-integration --file dev/d5/compose.yaml stop`, with `D5_PASSWORD_FILE` pointing
to the existing private password file. Do not use `down --volumes` as routine
cleanup. Removing these helpers does not remove the persistent volume; this work
includes no destructive cleanup command.

See [reviewed import and post-commit audit](IMPORT.md) for the approved D2 draft lot.
The auditor reads committed state without replaying the import or dispatching Plane.
