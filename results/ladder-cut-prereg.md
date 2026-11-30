# Cutting from Lean core on the ladder export (pre-registration)

Written 2026-11-30, before any cut was written. Not to be edited after it.

## Input

`D:\ladder-export\ladder.ndjson` (sha256 `4a673ad4225d185260e840997174039f95cc4d04f90d8b8ade7c49e16a368a38`),
its index (`ad5b05a0…`): 58,031 declaration lines, 6,138,971 expressions. Lean core is the
closet: almost all of it has nothing to do with the ladder.

## Tops

1. `Ladder.odd_meets_gauss`
2. `Nat.add_comm`
3. `List.length_append`

(`Nat.mul_comm` also exists and was not chosen.)

## Method

For each top: `tools/kernel_closure.py`, its `--verify`, then `tools/cut_export.py`. Cuts are
written to `D:\ladder-export`, not the repository. The closure rules are those in
`kernel_closure.py`'s docstring; they always include every kernel built-in the export defines.

## Recorded for each top

- declarations and expressions kept, as a percentage of the whole export;
- the axioms in the cut;
- the size of the cut file.

## Expectation

Each cut keeps **well under half** of the export (judged: under half of the declaration lines
and under half of the expressions, with the numbers shown); its axioms are a subset of
`propext`, `Classical.choice` and `Quot.sound`; and **nanoda accepts it**. No exact numbers are
predicted.

## Checks on each cut

- (a) both builders index it with no refusal;
- (b) nanoda accepts it with `permitted_axioms` `propext`, `Classical.choice`, `Quot.sound`,
  `unpermitted_axiom_hard_error` true, `nat_extension` and `string_extension` true, 4 threads;
- (c) every kept declaration has the same portable hash as in the original;
- (d) cutting the cut again from the same top gives the same bytes.

## Known when this was written

- **nanoda could not be built on this machine** (no C linker). So check (b), the expectation
  that nanoda accepts, and the planned baseline run on the whole export cannot be tested now.
  They stand as written and are marked NOT RUN until a checker exists.
- The tops need 39, 36 and 59 declarations by `path_find.py`'s rules, before any built-in is
  added. So "under half" was likely from the start.
