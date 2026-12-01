# Which module did each declaration come from? The Odd Ladder

2026-11-30. `tools/lean/ModuleOf.lean`, run with Lean 4.33.1 (no Mathlib, no `lake`) on the
compiled ladder: `Ladder.lean` SHA-256 `201b2f562d9fd32f57a6e801ac3e7f088b64f877d3eba0a2a54d3f338066b2e8`,
`Ladder.olean` `3aedacb489918d16a4ec4223ea2f5d4a3a5f2feba561e57924f94315a30eabe4`.

An export does not say which file anything came from. This program asks Lean, which knows.

    LEAN_PATH=<folder of Ladder.olean> lean --run tools/lean/ModuleOf.lean Ladder > ladder-modules.tsv

Output: `D:\ladder-export\ladder-modules.tsv`, not committed. **66,051 lines**, 4,213,913 bytes,
SHA-256 `23b03f1d2b8c52a85bb9d0d5dc306f9b95b982b89192d85269150ff573b37eb1`; name, tab, module,
sorted by name; loaded from 632 modules.

## Checks against the ladder index (`ad5b05a0…`)

| Check | Result |
|---|---|
| Every constant of every declaration in the index is listed exactly once | PASS (59,490 constants, 58,031 declaration lines) |
| No declaration line has constants from two modules | PASS |
| Every name beginning `Ladder.` maps to module `Ladder` | PASS (57) |
| Nothing else maps to `Ladder` | PASS |

## Count per top-level module

| Top-level module | Declaration lines | Constants |
|---|---|---|
| `Init` | 57,977 | 59,433 |
| `Ladder` | 54 | 57 |
| **all** | **58,031** | **59,490** |

The 54 lines under `Ladder` are more than the 31 definitions and theorems written in the file,
because Lean makes helper declarations of its own.

## Names Lean has that the export does not

The environment holds 6,561 more constants than the export, all from `Init`. By their names most are
helpers Lean generates (endings such as `_unsafe_rec`, `_flat_ctor`, `_sunfold`,
`_inherited_default`, `eq_def`), and some are unsafe functions such as `unsafeIO`. We have not
checked the exporter's rule for leaving them out. So the TSV is a lookup table for an export's
names, not a list of what the export holds.

## Limits

- One environment, one PC, one operating system. Whether another system gives the same bytes is not
  known.
- Not run on the RH proof: that needs its build, which we do not have.
