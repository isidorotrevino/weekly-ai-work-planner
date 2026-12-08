# I393 — Candidate-03 review boundaries

Offline helpers only; no SQL, HTTP, active connector or admission. Candidate-03
supersedes the candidate-02 policy reviewed in I392, without modifying its files.

Attribute names, including the independent selector, must already match
`[a-z0-9_][a-z0-9_-]{0,63}`. Uppercase/mixed-case declarations and aliases are
rejected anywhere in the context. There is no implicit case folding.

A declaration value ending in a backslash is rejected, including when spaces or
tabs follow it. Soft and hard continuations are not folded or interpreted. This
closed subset deliberately also rejects literal terminal backslashes; internal
backslashes, uppercase value text and a plus without a terminal backslash remain
literal data. Existing unset/conditional/include/block/recursive-value rejections
remain in force. Blank lines, line comments and unrelated empty boolean attributes
remain supported.

The complete context is checked before row extraction, even if none of the rows
uses the selected attribute. It must not be bypassed by an unused context blob.

The materializer now emits `d5.i393.requirement-import-contract.candidate-03.v1`.
The current validator compares against that complete reconstruction and does not
implicitly accept candidate-02. Historical candidate-02 evidence stays scoped to
its original commit; no acceptance or application is inherited by candidate-03.

Canonical TEXT locators, the pinned I389 identity ledger, independent capture and
target inputs, whole-manifest comparison and `RECONSTRUCTED_NOT_ADMITTED` are
preserved. The I389 target snapshot is not fresh capability evidence. Catalogue,
profile adoption, approval, transaction handler and remote conditions remain pending.

```bash
python3 -m unittest testing.D5.test_import_contract testing.D5.test_import_reconstruction testing.D5.test_source_locator -q
```

## HTML table structure repair (I397)

The experimental reviewer now requires balanced matching tags and supported parent
relationships. Inline markup must be inside a cell; paragraphs cannot nest. It
rejects duplicate attributes and non-unit rowspan/colspan instead of interpreting
merged-cell coordinates. Explicit unit spans and void `col`/`br` layout elements
remain supported. Explicit `aria-hidden=true` is checked without relying on casing
or surrounding whitespace. Unsupported closing tags cannot silently disappear.

Six previously accepted malformed/ambiguous inputs now fail. The pinned real
candidate still reconstructs unchanged. This restriction does not interpret CSS,
prove browser visibility, recover omitted HTML closures or adopt a general profile.
See [I397 evidence](../../docs/validation/D5-I397-html-structure-repair.json).
