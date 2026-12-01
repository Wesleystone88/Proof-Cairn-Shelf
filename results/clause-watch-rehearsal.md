# Clause watch, rehearsed on the RH and Odd Ladder shelves

2026-11-30, as pre-registered in
[clause-watch-rehearsal-prereg.md](clause-watch-rehearsal-prereg.md) (commit `03436f9`, pushed
before the run). Tool: `tools/clause_watch.py`.

**The expectation was NOT HELD.** 1,861 of the 9,223 shared declarations have different portable
hashes. The investigation below finds why: **an export does not keep the names of bound variables,
or their binder kinds, faithfully.** This matters for the shelf's fingerprints, not only for this
rehearsal.

## Counts

| | |
|---|---|
| Shared names | **9,223** (6,168 theorems, 2,832 definitions, 214 inductive blocks, 3 axioms, 2 opaque, 4 quot) |
| Same portable hash | **7,362** |
| Changed | **1,861** |
| Names set aside because two lines print them alike | 0 |
| On the ladder only | 48,808 declaration lines |
| On RH only | 1,459,195 declaration lines |

Most of the ladder's names are not on RH because the ladder export holds all of Lean's core, while
the RH export holds only what its theorems need.

## What differs

Each changed declaration was hashed again with one kind of detail ignored at a time.

| Differs only in | Declarations |
|---|---|
| names of bound variables | 1,754 |
| names and binder kinds (implicit, explicit, instance) | 107 |
| anything else | **0** |

For example `Decidable` has a binder called `val` on one shelf and `ofNat` on the other. In 1,338
entries one of the two first-differing names is an internal one carrying a module path.

All 1,861 names, with the first binder at which each differs:
[clause-watch-rehearsal-changed.tsv](clause-watch-rehearsal-changed.tsv). Both forms of every entry,
complete, are in `D:\ladder-export\clause-watch\changed.json.gz` (37.7 MB, not committed; SHA-256
`f53a01da0099fa717982be434ad12e7093d9249a99fdaef1b65c36596bda3a25`): each declaration line with its
ids replaced, and a table of 347,832 expression nodes.

## Why

**The exporter merges expressions that differ only in these details.** `lean4export` gives each
expression an id through a table keyed by Lean's default equality on `Expr` (`Export.lean`,
`visitedExprs`). Lean documents that equality as alpha-equivalence with binder annotations ignored
(`Lean/Expr.lean`, `Expr.eqv`). So two such expressions get one id, and the file keeps the names and
kinds of whichever the exporter met first. What it meets first depends on what else is being
exported.

Checked three ways:

| Check | Result |
|---|---|
| Ladder index: any two of its 6,138,971 expression rows equal apart from binder names and kinds? | none, as merging predicts |
| `Bool.and`'s argument names in Lean 4.33.1's environment | `x`, `y`. RH export: `x`, `y`. **Ladder export: an internal name, twice** |
| `Classical.byContradiction`'s in the environment | `p`, `h`, internal. Ladder export: the same. **RH export: `p`, internal, internal** |

So neither export is "the right one": each changes some names that the other keeps.

Meaning is not affected. Lean's kernel does not use a bound variable's name or its binder kind to
decide whether a term is well typed.

## What this means for the shelf

- The **portable fingerprint** (`reading_list_fingerprint.py`) includes binder names and kinds. It is
  portable across renumbering, as stone 2a showed, but **not across exports with different
  contents**.
- A clause watch built on it would report changes that are not changes: here, one in five.
- The kernel-cut check ("every kept declaration has the same hash") is not affected: a cut keeps the
  original rows.
- Reading-list fingerprints already published stay correct for the export they came from. They should
  not be compared across different exports.
- The three differences found between the RH solution and challenge exports were also in binder
  names. Whether they have this cause was not checked.

## Not pre-registered

Ignoring binder names and kinds, **all 9,223 shared declarations match**. This was found while
investigating, so it is not evidence for a prediction. A second fingerprint that ignores both looks
like the right one for the clause watch (stone 2b); it should be specified and pre-registered before
the Mathlib shelf is compared. No tool was changed.

## Limits

- Two shelves, both from Lean 4.33.1, both holding only core declarations in common.
- The merging was confirmed on the ladder export; the RH export's rows were not all tested.
- The exporter's source read here is the copy that made the ladder export (tag `v4.33.0`). The RH
  export was made by others.
