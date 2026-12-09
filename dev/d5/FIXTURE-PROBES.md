# Scoped Plane fixture probes

The user explicitly permits synthetic tests while keeping the six real product
intents blocked. This is separate from the D2 import approval. Existing YAML and
service configuration remain unchanged, including the default read-only policy.

`plane_fixture_probe` requires a private frozen plan and a matching separately
trusted fixture exception. It uses `Plane.call` from the existing plane-tickets
helper, instantiated from the explicitly provided configuration in memory. It does
not create `.plane.toml` or use the ordinary ticket-filing workflow to transform
the native five-field payload under test.

The guard allows at most two identical POSTs to one configured project collection,
plus at most six scoped GETs. External source/ID and name are synthetic; real IDs
are excluded. Reads of created items require IDs confirmed by this probe's 201
responses. PATCH, PUT and DELETE are rejected. TLS verification, redirect refusal,
bounded responses and no HTTP retry are enforced around the helper transport.

A private fsynced journal records the approved plan and each attempt before the
network call. The journal identity derives from the plan digest, so choosing a new
output filename cannot replay that plan. A stopped/uncertain run must be reconciled
from its journal, never blindly restarted. Approval files are trusted operator
inputs; a hash does not authenticate an untrusted approval document.

```bash
python3 -m unittest dev.d5.test_plane_fixture_probe -q
# Only with an explicit fixture exception and private paths:
python3 -m dev.d5.plane_fixture_probe --plan PRIVATE_PLAN --approval PRIVATE_APPROVAL --config EXISTING_YAML --helper EXISTING_PLANE_HELPER --out NEW_PRIVATE_RESULT
```

A 201/409 sample does not prove atomic uniqueness universally. Two verified distinct
objects for the same key would be a concrete counterexample. Record normalization,
lookup and uncertainty separately. The program never grants admission or dispatch
permission. Fixtures remain for review; there is no implicit deletion/compensation.
Removing the runner does not remove server records or private journals.

## Recorded runs and offline HTML classification

[I405–I406 findings](../../docs/design/D5-I406-SYNTHETIC-PLANE-FINDINGS.md)
record the actual creation and conditional-update diagnostics. The I406 one-off
private runner is separate; the I405 guard above still rejects PATCH. Never replay
either completed private plan. Two fixtures remain on the server for review.

`plane_html_observation.classify` only distinguishes exact text from one literal
attribute-free div wrapper. It performs no parsing, sanitizing, payload rewriting
or dispatch authorization. Additional differences remain unverified. Run locally:

```bash
python3 -m unittest dev.d5.test_plane_fixture_probe dev.d5.test_plane_html_observation -q
```
