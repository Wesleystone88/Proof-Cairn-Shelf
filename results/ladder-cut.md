# Cutting from Lean core on the ladder export

2026-11-30, as pre-registered in [ladder-cut-prereg.md](ladder-cut-prereg.md). Driver: `tools/ladder_cut_test.py`; full record in `ladder-cut.json`.

**nanoda accepts all three cuts** (added later on 2026-11-30; see "The kernel check"). It is one checker; Lean's own kernel has not been run on these files.

## Expectations

| Expectation | |
|---|---|
| Each cut keeps well under half of the export | **HELD** |
| Its axioms are a subset of `propext`, `Classical.choice`, `Quot.sound` | **HELD** |
| nanoda accepts it | **HELD** |

## What was kept

Whole export: 58,031 declaration lines, 6,138,971 expressions, 347,855,257 bytes.

| Top | Declarations | Expressions | File | Axioms in the cut | Quot package |
|---|---|---|---|---|---|
| `Ladder.odd_meets_gauss` | 477 (0.82%) | 15,667 (0.26%) | 1,037,996 bytes (0.30%) | `propext` | no |
| `Nat.add_comm` | 454 (0.78%) | 14,365 (0.23%) | 971,741 bytes (0.28%) | `propext` | no |
| `List.length_append` | 463 (0.80%) | 14,656 (0.24%) | 990,762 bytes (0.28%) | `propext` | no |

Most of each cut is the kernel built-ins, which every cut carries whatever its top (all 26 built-in names are in this export): the three tops need only 39, 36, 59 declarations by `path_find.py`'s rules, and the cuts hold about 477, 454, 463.

Each cut contains `propext` because every cut carries the kernel built-ins, and `Nat.land`, `Nat.lor` and `Nat.xor` need it (through `Nat.bitwise`, down to `eq_false`), as `path_find.py` shows on each cut's own index; `Ladder.odd_meets_gauss` and `Nat.add_comm` do not need it themselves, which fits Lean reporting no axioms for the ladder's theorems, while `List.length_append` does.

## Checks

| Check | `Ladder.odd_meets_gauss` | `Nat.add_comm` | `List.length_append` |
|---|---|---|---|
| (a) both builders index it, every file identical | PASS | PASS | PASS |
| (b) nanoda accepts it, strict | PASS (600 constants) | PASS (574 constants) | PASS (587 constants) |
| (c) same portable hash as the original, every kept declaration | PASS (477) | PASS (454) | PASS (463) |
| (d) cutting the cut again gives the same bytes | PASS | PASS | PASS |
| extra: holds everything `path_find.py` says the top needs | PASS (40) | PASS (37) | PASS (60) |

| Cut | SHA-256 |
|---|---|
| `Ladder.odd_meets_gauss` | `1be496a5934e9b2c7c2325f77e6800fe608a4fa16ae55b0e81810e5f587392c9` |
| `Nat.add_comm` | `69136986e041aa50eda406975d59f89afed4c84109d7b6d019d8de251a63918e` |
| `List.length_append` | `b937f1e6c5fc4254be592029812f8d9511eca02928d567752cadc0f075767291` |

The files are under `D:\ladder-export\cuts\`.

## The kernel check

**Checker:** `nanoda_bin` 0.4.17, as shipped inside the Lean 4.36.0 toolchain (already installed
on this PC; nothing was built). SHA-256 `a76bed8bc1091842ea7f85996464687ca3945edc6f8194237bf6963503d2d31b`.
It takes a JSON config file; `tools/nanoda_check.py` writes it.

**The three cuts, strict** (`propext`, `Classical.choice`, `Quot.sound` permitted; any other
axiom in the file is an error; Nat and String extensions on; 4 threads): **all accepted**, each
with every constant in the cut checked (600, 574, 587). Each run took under a second. nanoda also reported
one "pretty printer error: Unable to print axioms" on every successful run; it is not a type error.

**Baseline on the whole ladder export: REFUSED as specified.** With the three axioms and unused
ones left out, it stopped at `declaration not found in infer_const, Lean.trustCompiler`. Two
declarations of Lean's core, `Lean.reduceNat` and `Lean.reduceBool` (behind `native_decide`),
use that fourth axiom, so a checker that checks those two cannot accept the whole file under that
list. It is not a
version refusal: nanoda read the Lean 4.33 export.

**Diagnostic, not part of the pre-registration:** also permitting `Lean.trustCompiler`, nanoda
accepted the whole export (59,487 constants, no type errors, 18 s). That is why the checker is
taken to work here.

**Controls, each of which must be rejected, and was:**

| Input | Result |
|---|---|
| whole export, strict, three axioms | rejected: an axiom outside the three is declared |
| cut with one proof swapped for another | rejected: undeclared universe parameter |
| arena bad 002_badDef | rejected: types not equal |
| arena bad 009_forallSortBad | rejected: no sort could be inferred |
| arena bad 012_nonPropThm | rejected: a theorem's type is not a proposition |
| arena bad 019_tut06_bad01 | rejected: repeated universe parameter |
| cut where String.mk._proof_1 is given the proof of Char.ofNat._proof_2 | rejected: types not equal (the type check itself) |

## Three routes inside the cuts

From `path_find_readable.py` (`--via --fold`), on each cut's own index: the route to the farthest declaration the top needs (first in the alphabet). Read downwards; each name is used by the next. `match_1_1`-style names are not folded: the rule covers `match_N` only.

### `Ladder.odd_meets_gauss`: how it comes to need `Ladder.add_zero`

```text
Ladder.add_zero
  -> Ladder.add_comm   [via proof]
  -> Ladder.add_left_comm   [via proof]
  -> Ladder.gauss   [via proof]
  -> Ladder.odd_meets_gauss   [via proof]
```

### `Nat.add_comm`: how it comes to need `Unit.unit`

```text
Unit.unit
  -> _private.Init.Data.Nat.Basic.0.Nat.zero_add.match_1_1   [via proof]
  -> Nat.zero_add   [via proof]
  -> Nat.add_comm   [via proof]
```

### `List.length_append`: how it comes to need `List.append.match_1`

Folding turns that helper into its parent, `List.append`, so the route starts there.

```text
List.append
  -> List.instAppend   [via proof]
  -> List.length_append   [via statement]
```

## Limits

- **One checker.** nanoda accepting a cut shows the cut is enough for nanoda to check what is in it. Lean's kernel, and other checkers, were not run.
- The planned baseline did not pass as specified (above).
- Checks (c) and the extra one use tools written by the same author as the cutter.
- Lean core is a small closet. What this says about a large library is untested.
