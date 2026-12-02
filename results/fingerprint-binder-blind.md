# A binder-blind fingerprint (a draft, not adopted)

2026-12-01, branch `fingerprint-binder-blind`.

**The outcomes below were partly known before they were run, so nothing was pre-registered and none of this
is evidence for a prediction.** The clause-watch rehearsal had already found, after the fact, that all 9,223
shared declarations match when binder names and kinds are ignored; the statement check had already found that
its three differences were binder names.

## Why

`lean4export` gives one id to expressions that differ only in the names or kinds of bound variables, and keeps
those of whichever it met first. So the ordinary portable fingerprint, which includes them, can differ between
two exports with different contents although nothing a kernel looks at differs
(`results/clause-watch-rehearsal.md`, branch `clause-watch-rehearsal`).

## What the option does

`tools/reading_list_fingerprint.py --binder-blind` hashes exactly as before, except that every binder name (in
`lam`, `forallE` and `letE`) is replaced by one fixed placeholder, and every binder kind by `default`.
Everything else is unchanged, metadata included. **The ordinary fingerprint is still the default and its
values do not change.** The output says `"binder_blind": true`; the two kinds of hash must not be compared with
each other. The shelf-local fingerprint is the same either way.

## Tests

`tests/check_reading_list_fingerprint.py`, section F, on tiny hand-built exports:

| Change between two exports | Ordinary hash | Binder-blind hash |
|---|---|---|
| a binder's name | differs | same |
| a binder's kind | differs | same |
| a `let`'s name | differs | same |
| a binder's type | differs | differs |

The earlier checks of that file pass unchanged.

## Confirmation (a): the names the ladder and RH exports share

Ladder index `ad5b05a0…`, RH index `5a4ed377…`. 9,223 shared names, none set aside.

| Hash | Same | Differ |
|---|---|---|
| ordinary (run again for comparison) | 7,362 | 1,861 |
| binder-blind | **9,223** | **0** |

## Confirmation (b): the three L-function statements

The statement check's item (d): challenge index `56efa780…` against the RH index. The hashes were made by
`tools/statement_check.py`'s reading of each statement, with the tool's hasher swapped for the binder-blind one
by a script outside the repository; `statement_check.py` itself has no such option.

| Theorem | Listed (challenge / solution) | Differ, ordinary | Differ, binder-blind | Statement hash |
|---|---|---|---|---|
| `LFunction_ne_zero_of_half_lt_re` | 2,527 / 2,527 | `DirichletLNonvanishingRightOfHalf` | none | same |
| `LFunction_eq_zero_re` | 2,524 / 2,524 | `DirichletLZerosOnLine` | none | same |
| `LFunction_eq_zero_re_of_isPrimitive` | 2,565 / 2,565 | `PrimitiveDirichletLZerosOnLine` | none | same |

No names were on one side only. The published statement check keeps its marks: its expectation was about the
ordinary hash.

## Before anyone adopts it

- It ignores a change from an explicit to an implicit or instance argument. Such a change does not alter what
  the kernel accepts, but it does alter how a person writes the statement. A comparison meant for readers
  should still show it.
- The reasoning that binder names and kinds carry no meaning to the kernel is the same as in the rehearsal
  write-up; it was not checked separately here.
- A match says the two exports hold the same syntax apart from these details. It does not say the words are the
  right ones.
- The same author wrote the option, its tests and these runs.

## One test fails on this branch

The Microscope test `test_11_same_bytes_every_time` fails: its committed data records a fingerprint of six
tool files, and `reading_list_fingerprint.py` is one of them. A fresh build differs in **one field only**,
`source.tool_fingerprint`; the other 14 Microscope tests pass. The data was not rebuilt. The whole suite was
not run on this branch.
