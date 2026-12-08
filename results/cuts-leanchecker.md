# Lean's own kernel on the six cuts

2026-11-30. `leanchecker --from-export FILE`, from the Lean 4.36.0 toolchain already installed (Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`; `leanchecker.exe` SHA-256 `51f6b4098bb0d5b4a4de5c5f8501fac0c53d7236137b3f32d56b7e2717d05853`). It prints no version of its own.

**Lean's default kernel accepts all six cuts.** The files were exported with Lean 4.33.1; it did not decline them for that. This says each cut is enough for Lean's kernel to re-check what is in it. It says nothing about `riemannHypothesis`: no cut for it was checked.

The cuts are those of [ladder-cut.md](ladder-cut.md) and [rh-inner-cut.md](rh-inner-cut.md), which nanoda had already accepted. Those two files were written before this run and say Lean's kernel had not been run.

| Cut | From | Size (bytes) | SHA-256 | Time | Peak memory | Result |
|---|---|---|---|---|---|---|
| `Ladder.odd_meets_gauss` | Odd Ladder | 1,037,996 | `1be496a5934e...` | 0.7 s | 48 MB | accepts |
| `Nat.add_comm` | Odd Ladder | 971,741 | `69136986e041...` | 0.2 s | 48 MB | accepts |
| `List.length_append` | Odd Ladder | 990,762 | `b937f1e6c5fc...` | 0.2 s | 48 MB | accepts |
| `Nat.exists_infinite_primes` | RH | 10,850,645 | `98f720624dd4...` | 1.4 s | 63 MB | accepts |
| `irrational_sqrt_two` | RH | 43,313,887 | `8959b0046a6f...` | 6.3 s | 112 MB | accepts |
| `Complex.exp_pi_mul_I` | RH | 66,927,402 | `37efdbc8e61c...` | 9.6 s | 150 MB | accepts |

Each run printed `Lean default kernel accepts the solution` and exited 0.

## Controls: does it reject bad input?

| Input | Result |
|---|---|
| ladder cut with `String.mk._proof_1` given an undeclared universe | rejects: invalid reference to undefined universe level parameter |
| ladder cut where `String.mk._proof_1` is given another theorem's proof | rejects: declaration type mismatch |
| arena bad 002_badDef | rejects: declaration type mismatch |
| arena bad 009_forallSortBad | rejects: type expected |
| arena bad 012_nonPropThm | rejects: type of theorem is not a proposition |
| arena bad 019_tut06_bad01 | rejects: duplicate universe level parameter |

All six rejected, exit 1. In the two doctored cuts the changed declaration is not the cut's top, so the kernel replays the whole file, not only the theorem asked for.

## Limits

- Run by the same person who made the cuts, on one PC.
- `leanchecker` was not given a list of permitted axioms. That the cuts use only `propext`, `Classical.choice` and `Quot.sound` comes from the earlier runs.
- `leanchecker-paranoid` was not run.

## The catalogue

The six cuts now carry a `lean kernel` check and read **LEAN-CONFIRMED** (the rule of 2026-11-30: only Lean's own kernel gives a cut that level). The `riemannHypothesis` cut stays SINGLE-RUN. Their standing is still "checked by its maker": the level records acceptance by Lean’s kernel on the maker’s run. Human and AI credit are recorded separately.
