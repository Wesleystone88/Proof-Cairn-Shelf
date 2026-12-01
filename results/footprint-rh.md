# Axiom footprint

Index `5a4ed377f5628622`. 1,468,418 declarations. Made by `tools/axiom_footprint.py` from the index alone.

2026-11-30, as pre-registered in [footprint-rh-prereg.md](footprint-rh-prereg.md) (commit `42c1136`,
pushed before the run). Run 23:05 to 23:48. This is a map of which axioms the file's declarations
rest on. It is not a check of any proof.

| Expectation | | Measured |
|---|---|---|
| `riemannHypothesis` rests on exactly `propext`, `Classical.choice`, `Quot.sound` | **HELD** | those three (not blind: measured before by another walk) |
| `forward_references` is 0 and `passes` is 1 | **HELD** | 0 and 1 |

"Declarations" below are declaration lines: an inductive block counts once.

**`riemannHypothesis`** rests on: Classical.choice, Quot.sound, propext. Its statement alone: Classical.choice, Quot.sound, propext.

**`rhOfAll`** rests on: Classical.choice, Quot.sound, propext. Its statement alone: Classical.choice, Quot.sound, propext.

## Profile

| Axioms rested on | Declarations | Share |
|---|---|---|
| Classical.choice + Quot.sound + propext | 1,226,296 | 83.51% |
| Quot.sound + propext | 127,128 | 8.66% |
| propext | 62,649 | 4.27% |
| (none) | 47,267 | 3.22% |
| Quot.sound | 4,095 | 0.28% |
| Classical.choice | 477 | 0.03% |
| Classical.choice + propext | 404 | 0.03% |
| Classical.choice + Quot.sound | 102 | 0.01% |

## Where each axiom enters

Declarations that name the axiom in their own terms. Everything else that rests on it reaches it through one of these.

| Axiom | Declarations naming it |
|---|---|
| Classical.choice | 279 |
| Quot.sound | 245 |
| propext | 162,696 |

## Prior work

Measuring a library's axiom use is not new. "The Axiom Profile of Mathlib" (Zenodo 20710920, June
2026) measured 707,053 Mathlib declarations, found 25.09% rest on no axiom, and found choice
entering through a frontier of 206 declarations. The gonzalgo tool does similar work. Both run
inside Lean on a built project. What differs here is only that this reads the export file alone, so
it works where nobody has the build. Their figures and these are for different sets of declarations
and should not be compared as if they were one measurement. (Their figures are quoted from the notes
that came with the tool's draft; they were not re-checked here.)

## Limits

- The rule for "uses" is `path_find.py`'s. Lean's own `CollectAxioms` skips recursor rules, so for
  mutual inductive blocks it can report less.
- Checked before this run on the Euclid sample and the Odd Ladder only. All 27 ladder theorems
  matched Lean's `#print axioms`, but every one of those lists is empty, so that comparison cannot
  catch a missed axiom. No comparison with `#print axioms` was made on RH.
- For an inductive block, "statement" is the same as "uses".
- Same author as the other tools here.

The table with every constant's three sets is in `D:\rh-footprint\footprint-rh.tsv` (178 MB, not
committed; SHA-256 `0020c330a69357079d3c556ac0f58075b072a41eb48536a8a89f24feb118b956`).


## Added 2026-12-01, after the run

Codex's review found that an axiom's type-only set included the axiom itself. Fixed (branch `footprint`,
`tests/check_axiom_footprint.py` 3c). **The run above was not repeated.** From reading the code, none of its
numbers or marks depends on that field for an axiom: the profile counts "uses", the frontier counts direct
mentions, and both listed tops are theorems. The TSV on `D:` was written before the fix, so its
"statement" column is wrong on the rows of the three axioms.
