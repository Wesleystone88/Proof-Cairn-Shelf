# Per-field reads of `OpenLiteratureStatements`

Rule: [field-count-prereg.md](field-count-prereg.md), committed before the counter was written.
Tool: `tools/field_count.py`. Every number counts declarations (an inductive block is one).

- Structure: `UpperTheory.LiteratureTheorems.OpenLiteratureStatements`
- Lean version of the export: 4.33.1
- Tree: Sutherland's published export solution.ndjson of Alpöge's full proof, indexed as published (index D:/rh-index-pcs1); nothing extracted or rewritten by us
- Index fingerprint: `5a4ed377f562862271d3628ad5d7ac5f7b1e7c9e2d22821e25efca322f59fc54`
- Export sha256: `5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e`

"Named (ours)" and "named (James's filter)" are the two filters of the pre-registration.
James's filter is the one stated in its addendum 2 (`_private`, `_proof_<n>`, `match_<n>`,
`_cstage`); no exact list had been received. Under the pre-registration, a comparison with James's
named-only numbers uses the "James's filter" column.

## From `riemannHypothesis`

Root, by its parts: `["riemannHypothesis"]`.
Comparison with another counter: available.

Cone: 1468390 declarations.

Line 1, declarations that directly read the field (accessor declarations left out):

| field | all | named (ours) | named (James's) | + accessor: all | named (ours) | named (James's) | value only: all | named (ours) | named (James's) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| caraianiLocalGlobalDual | 2 | 2 | 2 | 3 | 3 | 3 | 2 | 2 | 2 |
| localLanglandsExists | 1 | 1 | 1 | 2 | 2 | 2 | 1 | 1 | 1 |
| galoisRepOfPolarizedPairLit | 1 | 1 | 1 | 2 | 2 | 2 | 1 | 1 | 1 |

"+ accessor" includes the field's own accessor declaration. "Value only" (descriptive) counts a declaration when the read occurs in its value; reads in types are ignored.

Line 2, declarations invoking the whole-structure eliminator (`.rec` or `.casesOn`; the declarations `.casesOn` and `.recOn` themselves left out):

| line | all | named (ours) | named (James's) |
|---|---:|---:|---:|
| eliminator | 0 | 0 | 0 |
| `.recOn` users (listed, not added) | 0 | 0 | 0 |

Descriptive, added after review C24: reads and invocations that are applied to a structure value, and bare mentions of the same constants (a declaration can be in both).

| line | applied only: all | named (ours) | named (James's) | bare mentions: all | named (ours) | named (James's) |
|---|---:|---:|---:|---:|---:|---:|
| caraianiLocalGlobalDual | 2 | 2 | 2 | 0 | 0 | 0 |
| localLanglandsExists | 1 | 1 | 1 | 0 | 0 | 0 |
| galoisRepOfPolarizedPairLit | 1 | 1 | 1 | 0 | 0 | 0 |
| eliminator | 0 | 0 | 0 | 0 | 0 | 0 |
| `.recOn` users | 0 | 0 | 0 | 0 | 0 | 0 |

Eliminator users:

- none

`.recOn` users:

- none

The declarations behind every line-1 number are listed in the JSON.
