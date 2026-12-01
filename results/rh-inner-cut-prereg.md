# Cutting smaller theorems from inside the RH export (pre-registration)

Written 2026-11-30, before any cut from the RH export was written with `kernel_closure.py`.
Not to be edited after it. This is JOB 9; it repeats the ladder cut test
([ladder-cut-prereg.md](ladder-cut-prereg.md)) on a large export.

## Input

The reference index of the RH export, `D:\rh-index-pcs1`, fingerprint
`5a4ed377f562862271d3628ad5d7ac5f7b1e7c9e2d22821e25efca322f59fc54`; export sha256
`5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e` (61.6 GB, 1,468,418
declaration lines).

## Tops

1. `Nat.exists_infinite_primes` (there are infinitely many primes)
2. `irrational_sqrt_two`
3. `Complex.exp_pi_mul_I` (Euler's identity)

Looked up before choosing: all three are declared theorems in the index, and so are
`Nat.Prime.two_le`, `Nat.Prime.one_lt`, `Nat.infinite_setOf_prime`, `Complex.exp_add`,
`Complex.exp_ne_zero`, `Complex.exp_zero`, `Complex.norm_exp` and `Real.exp_pos`, which were
not chosen.

## Method

`tools/rh_inner_cut.py`, which for each top runs `tools/kernel_closure.py`, its `--verify`,
then `tools/cut_export.py`. Cuts are written to `D:\rh-inner-cuts`, not the repository. The
closure rules are those in `kernel_closure.py`'s docstring; they always include every kernel
built-in the export defines.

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
- (b) nanoda (`nanoda_bin` 0.4.17 from the Lean 4.36.0 toolchain) accepts it with
  `permitted_axioms` `propext`, `Classical.choice`, `Quot.sound`,
  `unpermitted_axiom_hard_error` true, `nat_extension` and `string_extension` true, 4 threads;
- (c) every kept declaration has the same portable hash as in the original, computed with
  `reading_list_fingerprint.py --portable-of` on the original (the names-only option);
- (d) cutting the cut again from the same top gives the same bytes;
- extra: the cut holds everything `path_find.py` says the top needs in the original.

A step that fails or does not finish is reported as such. Sutherland reports that nanoda
accepted the whole RH export (read on his page, not re-run here), so a refusal of a cut points
at the cut, not at nanoda.

## Known when this was written

- On the ladder export the same steps passed for three tops (`ladder-cut.md`). The new driver
  was tried there on `Nat.add_comm` and reproduced that cut byte for byte, with every check
  passing.
- `cut_export.py` has been run on the RH export once, for a cut that dropped almost nothing
  (47 minutes, 10.9 GB peak). It has not been run for a cut that drops most of a large export,
  and this PC has 15.8 GB of memory. If it runs out of memory or takes too long, the tool may
  be changed, provided it is shown to write byte-identical cuts on the ladder; the change would
  be named in the results.
- No cut from the RH export has been checked by any kernel.
