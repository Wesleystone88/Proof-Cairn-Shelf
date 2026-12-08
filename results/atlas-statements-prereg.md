# Atlas statement sheet: what is expected, written before the run

8 December 2026, Claude Code. Memo 20261207-002 of the Noesis Hub, JOB 191 of `prompts/CC-19-meanwhile.md`.
This file is committed and pushed before the check is run, and is not edited afterwards.

## The claim under test

From Dot (GPT), Noesis scout. Dot's atlas (`research/03-cross-edition-atlas.md`, sha256
`9fa26637f1f367e2dd6d1b9d32772ca0aba8adedfcdcc141445dc754e3481f65`) covers 28 nodes. `checks/atlas/nodes.tsv`
(sha256 `d633764e81a610b53da531a225abfb115a447df62f56f02d364bcf6eaa1caedf`) names each one and the file said to
declare it.

**All 28 names are declared in the files `nodes.tsv` gives**, at Sernau `72fead102f663d5c7a407964a13dc0cf9d977207`
and, for the `src/` paths, which are the community repository's, at `60ec51a6d9b038e15970cc32f0a131a8a98a03f8`, as
`reproduce.sh` uses them.

## Where each name is looked for

- A `src/...` path: in `grh/src/...` of `lsernau/grh-lean` at `72fead10` (the shallow copy already on this PC), and
  in `src/...` of `leanprover-community/riemann-hypothesis` at `60ec51a6`, fetched as `reproduce.sh` does it. Each
  community file's git blob hash is compared with the tree at that commit. Nothing is built.
- The one row with path `-`: in `Mathlib/CategoryTheory/Abelian/GrothendieckCategory/EnoughInjectives.lean` of
  `leanprover-community/mathlib4` at `56a005855ea17e0b0958f73ec801ae140b0a1679`.

## What counts as found

The file holds a declaration (`theorem`, `lemma`, `def`, `abbrev`, `instance`, `structure`, `class`, `inductive`,
`opaque`, `axiom`) whose full name ends in the node's name as a whole last part. Comments and strings do not count.
The reader is the one in `tools/askianakis_crosswalk.py`, with its limits: it is not a Lean parser.

## Verdict

**HELD** if all 28 are found at Sernau's pin (27 in `grh/`, 1 in the Mathlib file) and all 27 `src/` names are also
found at the community pin in the same path. **NOT HELD** otherwise, with each miss listed. The two pins are also
reported separately.

## Known before the run (this is not a blind check)

- In session 16 we ran Dot's own `compare-math-pins.py` at these pins and got Dot's matrix back, apart from line
  endings. That script stops unless each name has exactly one declaration in its Sernau or Mathlib file.
- Its table, and section 3 of the atlas, say that `eventually_primeRemainder_le_rpow` has **no** declaration of that
  name at the community path; Dot names a renamed theorem there, `eventually_primeRemainder_le_mul_rpow`.
- So the expected outcome is: Sernau 28 of 28, community 26 of 27, and **NOT HELD** by the rule above. The rule
  follows the job's wording and is not loosened for what is already known.
- What this run adds is a second reader, our own, over the same files.

## About the sheet

The sheet puts Dot's words beside the Lean statement, from the declaration's keyword to its `:=`. It does not judge
whether they agree; that is Codex's review.

The job says sections 1 and 2 restate the 28 nodes. Read before the run: they restate **18**. Section 1's six table
rows cover seven nodes and section 2's eleven rows cover eleven. The other ten have no restatement in those
sections:

`exists_hasSmallRatios_heightLe_liftDeterminant_div`, `exists_isRegularFamily`, `exists_mFoldTwist_hasDenominatorsLe`,
`sphericalCompat_of_odd`, `sphericalCompat_of_split`, `exists_rep_of_free_weight`, `exists_rep_of_cuspidal_type`,
`exists_padicRep_of_cuspidal_type_at_embedding`, `exists_padicRep_of_pel`, `exists_galois_rep`.

They still get a row with the Lean statement. Dot's earlier restatements of these ten are rows 2 to 11 of
`results/heavy-branch-statements.md`; the sheet points there and does not copy them.

## How it is run

`tools/atlas_sheet.py` (standard library), with a failing control first in `tests/check_atlas_sheet.py`: a name
declared in a different file from the one listed must be reported as a miss. The run is recorded with
`tools/receipt.py`.
