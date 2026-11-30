# Stage 4, step 6: the reductor's first measurement (pre-registration)

Written 2026-11-29, before any run. Not to be edited after it.

## Input

The reference index of the real RH export, `pcs-index/1`, fingerprint
`5a4ed377f562862271d3628ad5d7ac5f7b1e7c9e2d22821e25efca322f59fc54`
(1,468,418 declarations, 1,065,214,335 expressions). The fingerprint is checked, and every
file is checked against `MANIFEST.json`, before the index is used.

## The top

**`riemannHypothesis`** (no namespace): a theorem, on export line 1,080,767,111, whose
statement is the single constant `RiemannHypothesis`.

How it was found:

- The RH repository's `comparator.json` lists it first under `theorem_names`, and
  `src/Challenge.lean` calls it "the headline claim, stated with Mathlib's definition only".
- `src/Main.lean` proves it outside any namespace.
- In the index, the only two names whose last part is `riemannHypothesis` or
  `RiemannHypothesis` are this theorem and the definition `RiemannHypothesis`.

## What "reachable" means

Exactly what `tools/path_find.py` means by "needed": A uses B when B's name appears as a
constant in A's type or value, or A projects a field out of structure B. For an inductive
block, the types of all its constants and its recursor rules are walked, and the block is one
declaration. Number and string literals are **not** counted as uses of `Nat` or `String`.
The top itself is not in the needed set; counts below say whether it is included.

## What is recorded

- **(a)** Reachable declaration lines, out of 1,468,418.
- **(b)** Distinct expressions used. **Counting rule:** the number of different expression ids
  that can be reached from the type and value roots of the top and of every reachable
  declaration (for an inductive block: all its constants' types and its rules' `rhs`), by
  following child links: `app` to `fn` and `arg`; `lam` and `forallE` to `type` and `body`;
  `letE` to `type`, `value` and `body`; `proj` to `struct`; `mdata` to `expr`. `bvar`, `sort`,
  `const` and literals have no children. Each id counts once, however often it is shared.
- **(c)** Every reachable axiom (a declaration line of kind `axiom`), by name.
- **(d)** Reachable declarations by top-level name prefix: the first part of the
  declaration's name. **These are names only, not modules** (STAGE4.md §6): a prefix does not
  say which library or file a declaration came from.
- **(e)** Run time and peak memory of the `path_find.py` run.

## Expectation

**The axioms reached are exactly `propext`, `Classical.choice` and `Quot.sound`, and
`sorryAx` is not among them.** Anything else that shows up is reported as found, not
explained away.

Nothing is predicted for (a), (b), (d) or (e).

## Methods

1. `python -I tools/path_find.py D:/rh-index-pcs1 riemannHypothesis --json`: a breadth-first
   walk from the top.
2. A cross-check of (a) and (c), written after this file: one backward sweep through the
   index in id order (FRAMEWORK.md Addendum 3), marking what is reached. Same definition,
   different method. The counts must agree. (b) comes from this sweep.

Both methods, and this file, are by the same author (Claude). Agreement between them is not
an independent confirmation, and no kernel checks anything here. Python only, at
below-normal priority.
