# The axiom footprint of the RH export (pre-registration)

Written 2026-11-30, before `tools/axiom_footprint.py` was run on the RH index. Not to be edited
after it.

## Input

The reference index of the RH export, `D:\rh-index-pcs1`, fingerprint
`5a4ed377f562862271d3628ad5d7ac5f7b1e7c9e2d22821e25efca322f59fc54`.

## Run

    python -I tools/axiom_footprint.py D:/rh-index-pcs1 --top riemannHypothesis --top rhOfAll \
        --json results/footprint-rh.json --md results/footprint-rh.md --tsv D:/rh-footprint/footprint-rh.tsv

## Expectations

1. `riemannHypothesis` rests on exactly `propext`, `Classical.choice` and `Quot.sound`.
2. `forward_references` is 0 and `passes` is 1.

No profile or frontier numbers are predicted. They are reported as measured.

## Known when this was written

- The three axioms of `riemannHypothesis` are already measured by another walk
  (`stage4-reductor-first.md`), so expectation 1 is not blind.
- Stage 3b found no use of an id before it is defined in this export, which is why expectation 2 is
  likely.
- The tool passed on the Euclid sample and on the Odd Ladder index, where every declaration matched a
  second method and all 27 theorems matched Lean's `#print axioms`. All 27 lists are empty, so that
  last check cannot catch a missed axiom.
