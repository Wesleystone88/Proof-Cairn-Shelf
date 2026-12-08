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

## Claude Code’s notes added after the tool run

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

## Outside comparison (closed, 5 December 2026)

Added after everything above, which is unchanged, as is the pre-registration.

**The other counter.** jackyreaps (James) built a per-field counter in meta-codex (`Core/FieldProjection.lean`)
to the agreed rule. He ran his tools on `lsernau/grh-lean` at `72fead10` (Sernau's editions), not on Alpöge's
original, and said he would not build the original.

**The structure in Sernau's editions.** Sernau's readable edition `grh/` has no declaration named
`OpenLiteratureStatements`: we found this in our index of it on 4 December (session 13). James confirmed it with
meta-codex on 4 December, after we had told him, so his confirmation is not blind. He says the structure exists
only in `grh-compact/`. Dot, Noesis scout, reported on 5 December that the exact name appears in neither edition.

**Claude Code’s exact-name search following Dot’s report, 5 December.** `lsernau/grh-lean` at `72fead102f663d5c7a407964a13dc0cf9d977207`, fetched at
depth 1 into a new folder and not checked out; `git grep -nF OpenLiteratureStatements` on that commit.

| folder | tracked files | of them `.lean` | exit code | matching lines |
|---|---:|---:|---:|---:|
| `grh/` | 818 | 805 | 1 | 0 |
| `grh-compact/` | 807 | 796 | 1 | 0 |

So the text `OpenLiteratureStatements` is in no tracked file of either folder at this commit. This agrees with
Dot's report. It does not agree with the statement that the structure exists in `grh-compact/`, as far as that
statement is about this name at this commit. A search for a name does not look for the same statements under
another name, and we did not look at other commits. As a control we added, the same command finds
`exists_galois_rep` (5 matching lines in `grh/`, 2 in `grh-compact/`).

**The structure in Alpöge's original** (positive control, from our copy of the source archive; both files have the
blob ids of commit `40e56bab`).

`src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean`,
lines 215-218:

```lean
structure UpperTheory.LiteratureTheorems.OpenLiteratureStatements : Prop where
  caraianiLocalGlobalDual : _root_.UpperTheory.One.M.Row
  localLanglandsExists : _root_.UpperTheory.Zero.LLC.RecTExists
  galoisRepOfPolarizedPairLit : _root_.UpperTheory.One.M.Row
```

`src/Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean`, lines 7-11:

```lean
theorem UpperTheory.FinalTheorems.everyCharacter_of_row (h : UpperTheory.GalStar.Row0b fun h rc => UpperTheory.Zero.LLC.IsRecT h rc) : UpperTheory.EveryCharacter :=
  UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin ⟨h, UpperTheory.Zero.LLC.recTExists, h⟩ (UpperTheory.One.vwin_of_row h)

theorem UpperTheory.FinalTheorems.everyCharacter : UpperTheory.EveryCharacter :=
  UpperTheory.FinalTheorems.everyCharacter_of_row UpperTheory.Gal.Int.galoisLocalGlobalStrong_recParameter
```

| field | what fills it there |
|---|---|
| `caraianiLocalGlobalDual` | `h`, the hypothesis of `everyCharacter_of_row`; `everyCharacter` gives it `UpperTheory.Gal.Int.galoisLocalGlobalStrong_recParameter` |
| `localLanglandsExists` | `UpperTheory.Zero.LLC.recTExists` |
| `galoisRepOfPolarizedPairLit` | the same `h` |

**No comparison was possible:** the two tools ran on different trees. Our count stands alone, and no match or
mismatch is claimed.

**His named-only filter.** It arrived on 4 December at 22:38 (New York), after our count was committed (3 December,
23:38). Recorded as received in an X message, whose formatting may have dropped underscores:

- `!n.isInternalDetail`
- `!s.startsWith "_private."`
- no dot-component starting with `proof`, `match`, `_cstage`, `_sunfold`, `_unary` or `_mutual`

**Post hoc, by name only:** would that filter drop any of our four reading declarations? No. The four are
`carU_local_global_of_literature`, `literature_automorphy`, `local_langlands_recT_exists_of_literature` and
`pair_u_of_literature`, each under `UpperTheory.LiteratureTheorems`. No dot-component begins with an underscore or
with any of the listed words, with or without a leading underscore; none begins with `private`; and none matches
`isInternalDetail` as Lean 4.33.1 defines it (`Lean/Data/Name.lean`; James's Lean version is not recorded). This is
a reading of four names. His tool was not run, and this says nothing about what it would find.

Receipt for the fetch, the search and the reading of the two files:
[field-count-close.receipt.json](field-count-close.receipt.json). The script that ran them is not part of the
repository; the commands it ran are the ones named above.
