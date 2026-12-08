# I391 — Candidate-02 review boundaries

> Historical candidate-02 guide. The current helpers implement
> [candidate-03](IMPORT-CANDIDATE-03.md); the original candidate-02 and its evidence
> remain unchanged and scoped to their original commits.

Offline review helpers only; no SQL, HTTP, active connector or admission.

The attribute context accepts blank lines, single-line `//` comments and unique
`:name: literal value` declarations. Empty unrelated boolean attributes are allowed.
Unsets, conditionals, includes, block comments, recursive values and other syntax
are rejected without interpreting or following them.

`source_locator` is canonical compact JSON **text**, schema `d5.source-locator.v1`,
with a lowercase SHA-256 capture pin and one explicit coordinate space:
observed original UTF-8 lines, observed HTML-fragment rows, or an attribute name
in the observed flat context. HTML rows begin at 2, after the header. Locators are
not persistent task identity or proof of a complete HTML source. Equivalent JSON
with another ordering, whitespace or duplicate keys is rejected.

```bash
python3 -m unittest testing.D5.test_import_contract testing.D5.test_source_locator -v
```

These helpers do not extend the approved source profiles. Removing their changes
reverts the candidate review behavior, without changing historical evidence.

## Whole-candidate reconstruction

`import_reconstruction.reconstruct_candidate` materializes the six-entry revision
from independently supplied I389 envelope bytes and their trusted file SHA-256,
three capture byte blobs, attribute name, and the separately observed Plane target
and backlog state. It never opens a candidate-supplied path. The identity ledger
comes from the pinned predecessor; no UUIDs are regenerated or external IDs adopted.

`validate_candidate` verifies the envelope digest, decodes all TEXT locators and
compares the complete canonical manifest with a fresh reconstruction. A candidate
re-sealed after changing a title, identity, field, target, policy or proof flag still
fails. Even mutually consistent forged D2/Plane fields fail against the source.

The trusted pin and inputs must not be read from the candidate being validated.
The target snapshot remains the I389 observation, not proof of freshness or write
capability. Validation returns `RECONSTRUCTED_NOT_ADMITTED`, never SQL/HTTP or
permission to apply. Catalogue, profile adoption, approval and remote conditions
remain separate pending preconditions.

```bash
python3 -m unittest testing.D5.test_import_reconstruction -v
```
