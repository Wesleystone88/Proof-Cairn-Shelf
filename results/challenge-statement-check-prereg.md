# The statement check against the challenge export (pre-registration)

Written 2026-11-30, before the challenge export was indexed. Not to be edited after it.

## Why

The five statements are also exported from the RH project's `src/Challenge.lean`, a file that
imports only Mathlib, so none of the project's own code runs when it is made. Comparing the
definitions behind the statements in that export with those in the solution's export shows
whether the project changed what the statements mean.

Comparator already checked that the solution proves these exact statements. This repeats the
statement half of that check with a different method, and names every definition.

## Inputs

| | |
|---|---|
| Challenge export | `D:\rh-challenge\challenge.ndjson`, sha256 `bd484ac9886a96f26b1d9a7a59ebd45b7a70d102c015d4f31f9302bbdd6ab2b9`, 350,862,311 bytes, from `https://math.mit.edu/~drew/grh/challenge.ndjson.zst`. Equals the sha256 the mirror's CI publishes |
| Solution (RH) index | `5a4ed377f562862271d3628ad5d7ac5f7b1e7c9e2d22821e25efca322f59fc54` |

## Method

Index the challenge export with both builders. For each of the five theorems
(`riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`,
`LFunction_eq_zero_re`, `LFunction_eq_zero_re_of_isPrimitive`), on each index: the reading list
by `tools/reading_list.py`'s rules; the portable hash of every declaration on it, and of the
theorem's statement, by `tools/reading_list_fingerprint.py`'s rules. Compare by name. On the RH
index only the declarations needed are hashed.

## Expectations

- (a) both builders index the challenge export with the same fingerprint;
- (b) the reading list of `riemannHypothesis` is the same set of names in the challenge export as
  in the RH export (`results/reading-list-rh.md`: 2,448 declarations);
- (c) every one of those declarations has the same portable hash in both exports, and so does
  `riemannHypothesis`'s own statement hash;
- (d) the same holds for the other four theorems in `Challenge.lean`.

No other numbers are predicted. Every difference is listed in full, both forms, and investigated.

## Already known when this was written

The RH reading list of `riemannHypothesis` (2,448 declarations) and the challenge export's
SHA-256 and first line (Lean 4.33.1, the same build as ours). Nothing else of the challenge
export has been looked at.
