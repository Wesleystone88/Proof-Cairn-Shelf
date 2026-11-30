# Stage 4, step 6: the reductor's first measurement

Run 2026-11-29 as pre-registered in [stage4-reductor-prereg.md](stage4-reductor-prereg.md).
Index `5a4ed377f5628622...`, top `riemannHypothesis`. Python 3.10.6, below-normal priority.

**Expectation: HELD.** The axioms reached are `Classical.choice`, `Quot.sound`, `propext`, and `sorryAx` is not among them.

## Results

| | | |
|---|---|---|
| (a) | Reachable declaration lines, not counting the top | **1,468,389** of 1,468,418 (1,468,390 with the top) |
| (b) | Distinct expressions used | **1,065,212,063** of 1,065,214,335 (2,272 not used) |
| (c) | Axioms reached | `Classical.choice`, `Quot.sound`, `propext` |
| | By kind | axiom 3, def 214,231, inductive 7,969, opaque 91, quot 4, thm 1,246,091 |
| | Longest shortest route to the top | 52 hops |
| | Names used but not defined in the export | 0 |

## What this means

**There is almost nothing to cut.** 28 declarations are not reached, and they are exactly the
last 28 declaration lines, all after `riemannHypothesis`. Every declaration line up to and
including the top is reached. FRAMEWORK.md Addendum 3 named this case in advance: an export
made from the theorem's dependencies has already had its dead code left out.

The unreached ones (the RH repository's other headline theorems and their helpers, and a few
definitions its export list asks for by name):

`RiemannZetaZerosOnLine._proof_1`, `RiemannZetaZerosOnLine`, `riemannZeta_eq_zero_re`, `DirichletLNonvanishingRightOfHalf`, `LFunction_ne_zero_of_half_lt_re`, `DirichletLZerosOnLine`, `Claim.HalfPlane._proof_1`, `Claim.Strip`, `Claim.Zeta`, `Claim.HalfPlane`, `Claim.factor_ne_zero`, `Claim.prim_zero`, `Claim.gamma_ne_zero`, `Claim.prim_reflect`, `Claim.strip`, `riemannZeta_def_of_ne_zero`, `Claim.zeta`, `claimAll`, `LFunction_eq_zero_re`, `PrimitiveDirichletLZerosOnLine`, `Formalism.VW.gammaFactor_ne_zero`, `Formalism.VW.critLine`, `critAll`, `LFunction_eq_zero_re_of_isPrimitive`, `Nat.lor`, `Nat.xor`, `String.mk._proof_1`, `String.mk`

This measures only what is **never reached**. It says nothing about what is reached but only
carried along (Addendum 3), and nothing about which declarations are the project's own.

## (d) By top-level name prefix

**Names only, not modules** (STAGE4.md §6): a prefix does not say which library or file a
declaration came from. (`_private` is how Lean marks private declarations.) There are 16,886
different prefixes; the 25 largest:

| Prefix | Reachable declarations |
|---|---|
| `GlobalTheory` | 615,490 |
| `Formalism` | 233,047 |
| `_private` | 112,310 |
| `GroundTheory` | 76,387 |
| `PositivityTheory` | 64,794 |
| `UpperTheory` | 58,416 |
| `ReciprocityTheory` | 43,839 |
| `PI` | 31,124 |
| `CategoryTheory` | 19,546 |
| `LateralTheory` | 13,645 |
| `CrystallineSemistableComparison` | 8,839 |
| `FunctorialResolution` | 6,278 |
| `CompanionTheory` | 6,089 |
| `AlgebraicGeometry` | 5,299 |
| `MeasureTheory` | 4,945 |
| `Set` | 3,532 |
| `Polynomial` | 3,080 |
| `Nat` | 3,016 |
| `Matrix` | 2,667 |
| `Finset` | 2,539 |
| `Algebra` | 2,407 |
| `List` | 2,300 |
| `Submodule` | 2,118 |
| `Ideal` | 2,043 |
| `Filter` | 2,020 |
| all other 16,861 prefixes | 142,619 |

The full list is in `stage4-reductor-sweep.json` (`by_prefix`).

## (e) Time and memory

| Run | Seconds | Peak working set | Peak private memory |
|---|---|---|---|
| `path_find.py` (includes checking every index file against the manifest) | 1,285.4 | 10.6 GB | 2.5 GB |
| backward sweep (706.5 s sweeping, the rest counting and writing) | 1,046.8 | 10.6 GB | 2.6 GB |

The working set includes the parts of the memory-mapped index that were in memory. The index
was read from a USB drive.

## Cross-check

A second method, one the walk from the top does not use: sweeps through the index from the last
line to the first (`tools/reductor_sweep.py`).

- **(a) and (c) agree.** The two sets of reachable declarations are the same name for name and
  kind for kind (1,468,389 of them), and so are the axioms.
- **It needed 2 passes, not one.** Pass 1 left 93 marks behind it, because a shared expression
  can name a constant whose declaration line comes later in the file than the expression.
  Pass 2 cleared them. FRAMEWORK.md Addendum 3 expected a single pass.
- **(b) comes from the sweep alone**, so it has not been cross-checked.
- **Both methods have the same author** (Claude), share the index reader and the definition of
  "needed", and read one index. Their agreement is not an independent confirmation, and **no
  kernel has checked anything here**.

## Limits of the definition

Number and string literals are not counted as uses. The reached expressions hold 27,168 number
literals and 162 string literals; `Nat` and `String` are both reached anyway.

## Files

- `stage4-reductor-first.json.gz`: `path_find.py --json` output (every reachable declaration with
  its hop count), gzipped because the 136,004,703 bytes uncompressed are over GitHub's 100 MB
  limit. SHA-256 of the **uncompressed** JSON:
  `0d444d3aa96f942646ea8e3a39e741cb438f5721518dc48104e815b3e94eacb9`.
- `stage4-reductor-sweep.json`: the sweep's counts.
