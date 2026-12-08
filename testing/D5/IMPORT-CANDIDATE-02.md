# I391 — Candidate-02 review boundaries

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
