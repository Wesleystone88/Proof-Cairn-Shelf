# Framework experiment 1b · the spine of `riemannHypothesis`

2026-11-30, as written in [FRAMEWORK.md](../FRAMEWORK.md), Addendum 6. Reference index
`5a4ed377f562862271d3628ad5d7ac5f7b1e7c9e2d22821e25efca322f59fc54`. Reports:
[spine-rh.md](spine-rh.md) and `spine-rh.json`.

**Every expectation held.** This is a map of which declarations depend on which. It is not a check
of the mathematics, and a large region is not by itself an important idea.

## Expectations

| Expectation (no numbers were predicted) | | What happened |
|---|---|---|
| The regions of the top's children do not overlap | **HELD** | they are separate subtrees of one tree, by construction; brute force did not test this for the small ones |
| Their sizes add up to exactly 1,468,389 | **HELD** | 30,348 children, summing to 1,468,389, the number of declarations reached |
| Every brute-force check matches (the three largest regions) | **HELD** | all three |

Also: the set of declarations reached equals `path_find.py`'s, which walks the index with its own
code. No names are used but undefined.

## What the spine looks like

**One child of the top holds almost everything.** `rhOfAll` has 1,417,175 declarations under it,
96.5%. The other 30,347 children are tiny: the largest has 177, and 23,235 have only themselves.
The spine is 50 deep.

| Region | Share | Depth | Name |
|---|---|---|---|
| 1,417,175 | 96.51% | 1 | `rhOfAll` |
| 1,414,945 | 96.36% | 2 | `allChi` |
| 1,414,944 | 96.36% | 3 | `UpperTheory.FinalTheorems.everyCharacter` |
| 983,217 | 66.96% | 4 | `UpperTheory.FinalTheorems.everyCharacter_of_row` |
| 849,480 | 57.85% | 5 | `UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin` |
| 543,325 | 37.00% | 6 | `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` |
| 451,610 | 30.76% | 7 | `UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound` |
| 153,377 | 10.45% | 8 | `GlobalTheory.Fc.S0.StageU.hypotheses_nonempty_of_unramified_exponents_alt` |

The 20 largest regions, all of the top's children, and both lists with helper names folded into
their parents are in the reports. Folding barely changes the largest regions: each of the 20 is a
single declaration.

## Brute force, and its reach

Each of the three largest regions was checked by deleting the declaration, walking again from the
top, and comparing what was lost with the region. All three matched. **The three are nested**
(`rhOfAll` contains `allChi`, which contains `everyCharacter`), so they test one chain near the top
and nothing further down. On the Odd Ladder every one of the 40 declarations was tested this way.
The deletion walks use the same list of direct uses as the tree, so they check the tree, not that
list.

## How it was run

`tools/spine_fast.py`: the walk that finds each declaration's direct uses is in C
(`tools/spine_c/spine_walk.c`), because a sample put the Python walk at about five hours. Everything
else is `spine.py`'s code. Before this run the C walk gave the same uses and identical reports as the
Python walk on the Euclid sample and the ladder (`tests/check_spine_fast.py`), and the ladder spine
was rechecked after the changes made to `spine.py` for Codex's review.

| | |
|---|---|
| The C walk | 611 s: 1,468,390 declarations, 114,113,194 direct uses, 2,584,502,198 expression visits |
| Tree and report | done at 803 s |
| Whole run, with the `path_find.py` comparison and brute force | 17:45 to 18:18 |
