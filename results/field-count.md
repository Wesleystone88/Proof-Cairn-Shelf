# Per-field reads of `OpenLiteratureStatements`

Rule: [field-count-prereg.md](field-count-prereg.md), committed before the counter was written.
Tool: `tools/field_count.py`. Every number counts declarations (an inductive block is one).

- Structure: `UpperTheory.LiteratureTheorems.OpenLiteratureStatements`
- Lean version of the export: 4.33.1
- Tree: the full export the index was built from; nothing extracted or rewritten
- Index fingerprint: `5a4ed377f562862271d3628ad5d7ac5f7b1e7c9e2d22821e25efca322f59fc54`
- Export sha256: `5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e`

"Named (ours)" and "named (James's filter)" are the two filters of the pre-registration.
James's filter is the one stated in its addendum 2 (`_private`, `_proof_<n>`, `match_<n>`,
`_cstage`); no exact list had been received. Under the pre-registration, a comparison with James's
named-only numbers uses the "James's filter" column.

## From `riemannHypothesis`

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

Eliminator users:

- none

`.recOn` users:

- none

The declarations behind every line-1 number are listed in the JSON.

## Notes added after the run (written by hand, not by the tool)

The receipt's sha256 for this file is that of the tool's own output, as committed just before these notes.

- The four declarations on line 1 are all theorems under `UpperTheory.LiteratureTheorems`, and each reads
  through the field's accessor, in its proof, not in its statement:
  `carU_local_global_of_literature` and `literature_automorphy` (`caraianiLocalGlobalDual`),
  `local_langlands_recT_exists_of_literature` (`localLanglandsExists`),
  `pair_u_of_literature` (`galoisRepOfPolarizedPairLit`).
- The three accessors are in the cone. The only `proj` reads of the structure found are the ones inside them.
- Line 2 is zero. This export declares no `OpenLiteratureStatements.casesOn` and no
  `OpenLiteratureStatements.recOn`; it declares `.rec`, and no declaration in the cone invokes it.
- The cone has 1,468,390 declarations. 200 of them use the structure's block or an accessor; those 200 were
  walked for reads.
- The counts are of declarations in Alpöge's proof as exported, at Lean 4.33.1. They say who reads a field
  directly. They say nothing about how much of the proof depends on it.
- Post hoc, as a check on the code: the same four names, with the same fields, are the direct users found by
  the separate walker `tools/literature_direct.py` (results/literature-bundles.md), which looked only at
  theorems with the structure as a binder.
- No numbers from James's tool had been seen when these counts were committed. Nothing is compared here,
  and no match is claimed. James's root theorem and exact filter list had not been named, so there is no
  count from a James root.
