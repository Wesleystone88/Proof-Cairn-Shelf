# Counting from the five theorems (pre-registration)

Written 2026-11-30, before the run on the real index. Not to be edited after it.

## Input

The reference index of the real RH export, `pcs-index/1`, fingerprint
`5a4ed377f562862271d3628ad5d7ac5f7b1e7c9e2d22821e25efca322f59fc54`.

## Tops

The five `theorem_names` of the RH repository's `comparator.json`:

1. `riemannHypothesis`
2. `riemannZeta_eq_zero_re`
3. `LFunction_ne_zero_of_half_lt_re`
4. `LFunction_eq_zero_re`
5. `LFunction_eq_zero_re_of_isPrimitive`

## Tool

`tools/closure_count.py`, sha256
`82d867b4fba645cc51a8f83f04619a327a00e3ff5241b6899a69f1512d2800e4`. It uses
`tools/path_find.py`'s rules (sha256 `419288fb…`, unchanged) and starts the walk from all five
tops at once. Checked on the Odd Ladder index before this was written
(`tests/check_closure_count.py`): with one top, 117 constants, it equals `path_find.py` in
reached set and hop counts; with five tops, 40 trials, it equals the union of five separate
walks.

## What is counted

**Constants**, not declaration lines. A constant is one name a declaration line defines; an
inductive block counts every constant it defines.

- **(A)** every constant reached, the five tops included
- **(B)** (A) minus the five tops
- **(C)** (A) minus any top that no other top reaches

Every constant not reached is listed. No other definition is tried after seeing the result.

## Prediction

**(A) = 1,484,729 = 1,484,733 − 4.** The four are `Nat.lor`, `Nat.xor`, `String.mk` and
`String.mk._proof_1`, which the export lists as roots but no theorem reaches.

1,484,729 is the figure Rubinstein gives. How Rubinstein counted is not stated, so a mismatch
is a question to explain, not a failure.

Nothing is predicted for (B) or (C).

## What was already known when this was written

This prediction is not made blind.

- 1,484,733 is the constant total in this index's header, already recorded in
  `results/stage4-compiled-real.md`.
- The walk from `riemannHypothesis` alone (`results/stage4-reductor-first.md`, 2026-11-29)
  left 28 declaration lines unreached, and its list includes the other four theorems, their
  helpers, and the four names above. So the open part of the prediction is whether walking
  from the other four theorems reaches the other 24 lines and nothing among these four.
- One detail of the wording: the RH repository's `export-targets.txt` names `Nat.lor`,
  `Nat.xor` and `String.mk`. It does not name `String.mk._proof_1`, which is presumably there
  because `String.mk` needs it.
