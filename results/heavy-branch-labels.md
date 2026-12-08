Descriptive. Labels and citations are their authors'; this file only places them on our map.

# Labels on the heavy branch of the readable edition

5 December 2026, Claude Code (JOBs 150 and 151). Tools: `tools/pin_check.py`, `tools/heavy_labels.py`.
Full output: [heavy-branch-labels.json](heavy-branch-labels.json) and [heavy-branch-pins.json](heavy-branch-pins.json).
The rows come from a report by Dot (GPT), Noesis scout (sha256 `f233b715f46f3a8a05f0187c562007ea289e32ab26b80248d18846e2c3451a67`);
each pin was checked against our copy of the source or a pinned download. We make no judgment on whether
a label is right, or that a quoted line is about the declaration it is listed under. Not pre-registered.

Map: the spine of `riemannHypothesis` on the readable edition (index fingerprint
`d852456763f84224e2d684570f1bfeb7da29425340ec4194a4393bb74197c8b9`, tree sha256 `3761208d4e0f12203a6e16e8071bc12cb06b207bdac5fd188e6329c9d5e1470e`).
A region is itself and everything only it leads to; depth counts from `riemannHypothesis`; the trunk
follows the largest child while it holds at least half of its parent's region.

## Where the declarations sit

| declaration | region | depth | immediate dominator | on trunk | outside label | labels | literature |
|---|---:|---:|---|---|---|---:|---:|
| `New.Data.integral_forms_long` | 54,710 | 6 | `New.star_inequality` | yes | yes | 9 | 0 |
| `New.Data.exists_hasSmallRatios_heightLe_liftDeterminant_div` | 49,424 | 7 | `New.Data.integral_forms_long` | yes | yes | 3 | 0 |
| `New.exists_isRegularFamily` | 45,792 | 8 | `New.Data.exists_hasSmallRatios_heightLe_liftDeterminant_div` | yes | yes | 9 | 5 |
| `New.Selmer.exists_mFoldTwist_hasDenominatorsLe` | 44,632 | 9 | `New.exists_isRegularFamily` | yes | yes | 4 | 0 |
| `New.GaloisRep.sphericalCompat_of_odd` | 32,974 | 10 | `New.Selmer.exists_mFoldTwist_hasDenominatorsLe` | yes | yes | 6 | 4 |
| `New.GaloisRep.sphericalCompat_of_split` | 32,693 | 11 | `New.GaloisRep.sphericalCompat_of_odd` | yes | yes | 4 | 1 |
| `_private.Lib.GaloisRep.Main.SplitCase.0.New.GaloisRep.exists_rep_of_free_weight` | 32,106 | 12 | `New.GaloisRep.sphericalCompat_of_split` | yes | no external label found | 1 | 0 |
| `New.GaloisRep.exists_rep_of_cuspidal_type` | 32,096 | 13 | `_private.Lib.GaloisRep.Main.SplitCase.0.New.GaloisRep.exists_rep_of_free_weight` | yes | yes | 4 | 1 |
| `_private.Lib.GaloisRep.Main.SeedRepresentation.0.New.GaloisRep.exists_padicRep_of_cuspidal_type_at_embedding` | 31,880 | 14 | `New.GaloisRep.exists_rep_of_cuspidal_type` | yes | no external label found | 1 | 0 |
| `_private.Lib.GaloisRep.Main.SeedRepresentation.0.New.GaloisRep.exists_padicRep_of_pel` | 31,114 | 15 | `_private.Lib.GaloisRep.Main.SeedRepresentation.0.New.GaloisRep.exists_padicRep_of_cuspidal_type_at_embedding` | yes | no external label found | 1 | 0 |
| `New.Variety.Model.exists_galois_rep` | 13,708 | 16 | `_private.Lib.GaloisRep.Main.SeedRepresentation.0.New.GaloisRep.exists_padicRep_of_pel` | no | yes | 8 | 5 |
| `New.Selmer.denominatorLe_clearingBound` | 3,626 | 10 | `New.Selmer.exists_mFoldTwist_hasDenominatorsLe` | no | yes | 6 | 2 |
| `New.Data.heightLe_liftDeterminant_ratio` | 2,539 | 8 | `New.Data.exists_hasSmallRatios_heightLe_liftDeterminant_div` | no | yes | 6 | 2 |
| `New.Exchange.exchange_identity` | 2,155 | 7 | `New.Data.integral_forms_long` | no | yes | 8 | 6 |
| `CategoryTheory.IsGrothendieckAbelian.enoughInjectives` | 2,072 | 17 | `New.Variety.Model.exists_galois_rep` | no | no external label found | 1 | 0 |
| `New.Variety.ThetaNull.nonempty_universalFamily` | 1,784 | 16 | `_private.Lib.GaloisRep.Main.SeedRepresentation.0.New.GaloisRep.exists_padicRep_of_pel` | no | yes | 5 | 4 |
| `New.exists_length_shaOdd_le` | 598 | 9 | `New.exists_isRegularFamily` | no | yes | 8 | 4 |
| `New.GaloisRep.IsSplitPrimeToDisc.exists_place_above_ne` | 345 | 12 | `New.GaloisRep.sphericalCompat_of_split` | no | yes | 3 | 0 |
| `New.Variety.exists_isCoefficientSystem` | 268 | 15 | `_private.Lib.GaloisRep.Main.SeedRepresentation.0.New.GaloisRep.exists_padicRep_of_cuspidal_type_at_embedding` | no | yes | 5 | 3 |
| `New.GaloisRep.exists_weak_baseChange` | 261 | 11 | `New.GaloisRep.sphericalCompat_of_odd` | no | yes | 2 | 0 |
| `New.GaloisRep.Attached.isLabelledAt` | 174 | 10 | `New.Selmer.exists_mFoldTwist_hasDenominatorsLe` | no | no external label found | 0 | 1 |
| `New.GaloisRep.exists_galRep_charpoly_eq_of_forall_embedding` | 109 | 14 | `New.GaloisRep.exists_rep_of_cuspidal_type` | no | no external label found | 1 | 0 |
| `New.GaloisRep.sphericalCompat_std` | 89 | 10 | `New.Selmer.exists_mFoldTwist_hasDenominatorsLe` | no | no external label found | 0 | 7 |
| `New.HasNoSmallRelations.exists_mem_jumps` | 3 | 13 | `_private.Lib.GaloisRep.Main.SplitCase.0.New.GaloisRep.exists_rep_of_free_weight` | no | no external label found | 1 | 0 |

"Outside label" means a held label pinned outside the Lean source files (a repository document or
an exposition). Many of those name a module, a topic or a counterpart in another edition: the source
column carries that scope.

## Labels by declaration

### `New.Data.integral_forms_long`

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [LongForms.lean, lines 208-214](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L208-L214) | “Theorem C: integral forms are long.” |  |
| Sernau GUIDE.md | [GUIDE.md, line 13](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md#L13) | “integral forms are long” |  |
| Community GUIDE.md | [GUIDE.md, line 13](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/GUIDE.md#L13) | “integral forms are long” |  |
| Sernau INDEX.md | [INDEX.md, line 18](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/INDEX.md#L18) | “Theorem C, the lower bound” |  |
| Community INDEX.md | [INDEX.md, line 18](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/INDEX.md#L18) | “Theorem C, the lower bound” |  |
| Sernau CONTENTS.md | [CONTENTS.md, line 274](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/CONTENTS.md#L274) | “Theorem C” |  |
| Community CONTENTS.md | [CONTENTS.md, line 272](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/CONTENTS.md#L272) | “Theorem C” |  |
| nasqret tour, names compact counterpart | [tour.pdf, p. 11 (not on p. 59)](https://github.com/nasqret/riemann-rev/blob/b44615af90e35c91d20138ca96b43fed674b274a/writeup/paper/tour.pdf#page=11) | “integral forms are long” |  |
| Rubinstein outline | [rh-outline.pdf, p. 40](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf#page=40) | “Integral forms are long: Theorem C” |  |

### `New.Data.exists_hasSmallRatios_heightLe_liftDeterminant_div`

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [LongForms.lean, lines 136-139](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L136-L139) | “Single lifts at good twists.” |  |
| nasqret tour, topic-level; compact note titles | [tour.pdf, p. 60 (not on p. 38, 39, 40)](https://github.com/nasqret/riemann-rev/blob/b44615af90e35c91d20138ca96b43fed674b274a/writeup/paper/tour.pdf#page=60) | “ratio of lift volumes” |  |
| Rubinstein outline, topic-level | [rh-outline.pdf, p. 41](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf#page=41) | “One lift and Hecke L-values” |  |

### `New.exists_isRegularFamily`

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [FitTwistsExist.lean, lines 514-517](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L514-L517) | “Twists with few congruences.” |  |
| Sernau INDEX.md | [INDEX.md, line 71](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/INDEX.md#L71) | “m-fold twists” |  |
| Community INDEX.md | [INDEX.md, line 71](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/INDEX.md#L71) | “m-fold twists” |  |
| Sernau CONTENTS.md | [CONTENTS.md, line 361](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/CONTENTS.md#L361) | “m-fold twists” |  |
| Community CONTENTS.md | [CONTENTS.md, line 359](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/CONTENTS.md#L359) | “m-fold twists” |  |
| Community GUIDE.md | [GUIDE.md, line 109](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/GUIDE.md#L109) | “one logarithmic bound γ_ℓ” |  |
| Sernau module docstring | [FitTwistsExist.lean, lines 12-13](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L12-L13) | “family of `m`-fold twists” |  |
| nasqret tour, related compact `exists_isFitFamily` | [tour.pdf, p. 42 (not on p. 60)](https://github.com/nasqret/riemann-rev/blob/b44615af90e35c91d20138ca96b43fed674b274a/writeup/paper/tour.pdf#page=42) | “fit families exist” |  |
| Rubinstein outline, topic-level | [rh-outline.pdf, p. 41](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf#page=41) | “The choice of twists” |  |
| Sernau REFERENCES.md (FitTwistsExist module; work found, no place given) | [REFERENCES.md, line 160](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md#L160) |  | “Mazur-Tate” |
| Community REFERENCES.md (FitTwistsExist module; work found, no place given) | [REFERENCES.md, line 160](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/REFERENCES.md#L160) |  | “Mazur-Tate” |
| Sernau source literature note (Prasanna, Integrality of a ratio of Petersson norms, 2006; related work) | [FitTwistsExist.lean, lines 40-41](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L40-L41) |  | “Prasanna” |
| Sernau source literature note (Klosin, Congruences among modular forms on U(2,2) and the Bloch–Kato conjecture, 2009; related work) | [FitTwistsExist.lean, lines 41-42](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L41-L42) |  | “Klosin” |
| Sernau source literature note (Mazur–Rubin, Ranks of twists of elliptic curves, 2010; related work) | [FitTwistsExist.lean, line 42](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L42) |  | “Mazur–Rubin” |

### `New.Selmer.exists_mFoldTwist_hasDenominatorsLe`

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [FitTwistsExist.lean, lines 466-475](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L466-L475) | “few congruences at one prime” |  |
| Sernau module docstring | [FitTwistsExist.lean, line 17](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L17) | “one prime and one isomorphism” |  |
| nasqret tour, topic-level | [tour.pdf, p. 43](https://github.com/nasqret/riemann-rev/blob/b44615af90e35c91d20138ca96b43fed674b274a/writeup/paper/tour.pdf#page=43) | “A denominator is a congruence” |  |
| Rubinstein outline, topic-level | [rh-outline.pdf, p. 41](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf#page=41) | “Denominators” |  |

### `New.GaloisRep.sphericalCompat_of_odd`

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [OddRank.lean, lines 412-418](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/OddRank.lean#L412-L418) | “each has an attached representation.” |  |
| Sernau INDEX.md | [INDEX.md, line 244](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/INDEX.md#L244) | “odd-rank” |  |
| Community INDEX.md | [INDEX.md, line 242](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/INDEX.md#L242) | “odd-rank” |  |
| Sernau CONTENTS.md | [CONTENTS.md, line 834](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/CONTENTS.md#L834) | “descent” |  |
| Community CONTENTS.md | [CONTENTS.md, line 839](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/CONTENTS.md#L839) | “descent” |  |
| Sernau module docstring | [OddRank.lean, lines 22-26](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/OddRank.lean#L22-L26) | “a stably unramified CM field” |  |
| Sernau REFERENCES.md (OddRank module not covered in comparison) | [REFERENCES.md, line 282](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md#L282) |  | “`Lib/GaloisRep/Main/OddRank`*” |
| Sernau source literature note (Chenevier–Harris) | [OddRank.lean, lines 50-51](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/OddRank.lean#L50-L51) |  | “Thm 3.2.3” |
| Sernau source literature note (Labesse) | [OddRank.lean, lines 51-52](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/OddRank.lean#L51-L52) |  | “Cor. 5.3” |
| Sernau source literature note (BLGGT) | [OddRank.lean, lines 52-53](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/OddRank.lean#L52-L53) |  | “Thm 2.1.1.” |

### `New.GaloisRep.sphericalCompat_of_split`

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [SplitCase.lean, lines 560-567](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SplitCase.lean#L560-L567) | “attached Galois representation.” |  |
| Sernau CONTENTS.md | [CONTENTS.md, line 833](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/CONTENTS.md#L833) | “the split case” |  |
| Community CONTENTS.md | [CONTENTS.md, line 838](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/CONTENTS.md#L838) | “the split case” |  |
| Sernau module docstring | [SplitCase.lean, lines 16-17](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SplitCase.lean#L16-L17) | “a spherical place `u`” |  |
| Sernau source literature note | [SplitCase.lean, line 40](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SplitCase.lean#L40) |  | “see `Lib.GaloisRep.Main.OddRank`” |

### `_private.Lib.GaloisRep.Main.SplitCase.0.New.GaloisRep.exists_rep_of_free_weight`

**No external label found.** In-source docstring, [SplitCase.lean, lines 455-462](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SplitCase.lean#L455-L462):

```lean
/-- Let `a` be odd, and let `v` and `x` lie over the split place of `QuadField D` below `z`, apart
from `u` and from each other. Let `u` lie over a split place of `QuadField D` prime to `D`, and let
`u = z` if `u` is above `ℓ`. Let the level `K` with character `χ` have the cuspidal type `ϑ` at `v`,
and let the form `g` of type `χ` and weight `μ` have Hecke polynomials `Q` off `U`. Let `μ` agree
with `κ` at the infinite places that induce `u` or its conjugate and be free at the others (the
integers `-∑_{j < h < a} (μ_h + 1)` satisfy `New.HasNoSmallRelations`). Then a continuous
representation has characteristic polynomials `Q` at most Frobenius elements and, if `u` and its
conjugate are off `U`, satisfies the spherical clause at `u` with the jumps of `κ`. -/
```

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [SplitCase.lean, lines 455-463](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SplitCase.lean#L455-L463) | “be free at the others” |  |

### `New.GaloisRep.exists_rep_of_cuspidal_type`

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [SeedRepresentation.lean, lines 813-822](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L813-L822) | “cohomological cuspidal forms” |  |
| Sernau CONTENTS.md | [CONTENTS.md, line 832](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/CONTENTS.md#L832) | “free jumps” |  |
| Community CONTENTS.md | [CONTENTS.md, line 837](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/CONTENTS.md#L837) | “free jumps” |  |
| Sernau module docstring | [SeedRepresentation.lean, lines 16-18](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L16-L18) | “Hecke polynomials” |  |
| Sernau source literature note | [SeedRepresentation.lean, line 42](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L42) |  | “see `Lib.GaloisRep.Main.OddRank`” |

### `_private.Lib.GaloisRep.Main.SeedRepresentation.0.New.GaloisRep.exists_padicRep_of_cuspidal_type_at_embedding`

**No external label found.** In-source docstring, [SeedRepresentation.lean, lines 676-681](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L676-L681):

```lean
/-- The representation for one embedding. Under the hypotheses of
`New.GaloisRep.exists_rep_of_cuspidal_type` other than the free jumps, for each complex embedding
`τ₀` of `E` some continuous representation satisfies `IsSphericalAbove` at the places of the
Frobenius data along `mostFrobenii E`, at `v`, and at `w'` if `w'` and its conjugate are outside
`S`: the jumps of `κ` at `τ₀` occur among its jumps, with no condition at the other embeddings, and
`ιℓ (P w)` kills its Frobenius elements. -/
```

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [SeedRepresentation.lean, lines 676-682](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L676-L682) | “one embedding” |  |

### `_private.Lib.GaloisRep.Main.SeedRepresentation.0.New.GaloisRep.exists_padicRep_of_pel`

**No external label found.** In-source docstring, [SeedRepresentation.lean, lines 507-513](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L507-L513):

```lean
/-- Galois representations from the cohomology of a PEL model: for PEL data `D` with neat level,
`D.β = betaK d`, good at the safe places, a safe place `v`, and a multiset `J` of nonnegative
integers each occurring in weight `ν + 1` for `θ`, some continuous representation satisfies
`IsSphericalAbove` at every safe place `w`: the members of `J` occur among its jumps at the
embedding `algebraMap E ℂ`, with no condition at the other embeddings, and the Hecke polynomial of
`ιℓ ∘ θ w` kills its geometric Frobenius elements. The model lives over the localisation at the
integers that lie in no safe place. -/
```

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [SeedRepresentation.lean, lines 507-514](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L507-L514) | “cohomology of a PEL model” |  |

### `New.Variety.Model.exists_galois_rep`

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [Eigenspace.lean, lines 682-689](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Shimura/Eigenspace.lean#L682-L689) | “cut out of the cohomology of the model `X`” |  |
| Sernau GUIDE.md | [GUIDE.md, line 30](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md#L30) | “Shimura varieties” |  |
| Community GUIDE.md | [GUIDE.md, line 54](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/GUIDE.md#L54) | “Shimura varieties” |  |
| Sernau INDEX.md | [INDEX.md, line 300](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/INDEX.md#L300) | “Hecke eigensystem” |  |
| Community INDEX.md | [INDEX.md, line 297](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/INDEX.md#L297) | “Hecke eigensystem” |  |
| Sernau CONTENTS.md | [CONTENTS.md, line 1036](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/CONTENTS.md#L1036) | “Hecke eigensystems” |  |
| Community CONTENTS.md | [CONTENTS.md, line 1044](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/CONTENTS.md#L1044) | “Hecke eigensystems” |  |
| Sernau module docstring | [Eigenspace.lean, lines 44-48](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Shimura/Eigenspace.lean#L44-L48) | “cohomology of `Z`” |  |
| Sernau REFERENCES.md (Eigenspace module not covered in comparison) | [REFERENCES.md, line 311](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md#L311) |  | “`Lib/Shimura/Eigenspace`*” |
| Sernau source literature note | [Eigenspace.lean, lines 53-55](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Shimura/Eigenspace.lean#L53-L55) |  | “cuspidal forms on `GL_n` (Shin)” |
| Sernau source literature note (Deligne) | [Eigenspace.lean, lines 99-102](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Shimura/Eigenspace.lean#L99-L102) |  | “Thm 4.9” |
| Sernau source literature note (Harris–Taylor) | [Eigenspace.lean, lines 99-102](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Shimura/Eigenspace.lean#L99-L102) |  | “ch. VII” |
| Sernau source literature note (Wedhorn) | [Eigenspace.lean, lines 99-102](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Shimura/Eigenspace.lean#L99-L102) |  | “Congruence relations” |

### `New.Selmer.denominatorLe_clearingBound`

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [DenominatorBound.lean, lines 1316-1321](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/DenominatorBound.lean#L1316-L1321) | “pairings with the forms integral at all places above `ℓ`” |  |
| Sernau INDEX.md (module label) | [INDEX.md, line 77](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/INDEX.md#L77) | “denominators” |  |
| Community INDEX.md (module label) | [INDEX.md, line 77](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/INDEX.md#L77) | “denominators” |  |
| Sernau CONTENTS.md (module label) | [CONTENTS.md, line 387](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/CONTENTS.md#L387) | “denominators” |  |
| Community CONTENTS.md (module label) | [CONTENTS.md, line 386](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/CONTENTS.md#L386) | “denominators” |  |
| nasqret compact notes, related `denominatorLe_rowBudget` | [fit-twists.pdf, p. 3 (not on p. 25)](https://github.com/nasqret/riemann-rev/blob/b44615af90e35c91d20138ca96b43fed674b274a/writeup/browse/notes/fit-twists.pdf#page=3) | “the denominator of the projection to lifts” |  |
| Sernau REFERENCES.md (module listed among citations outside check) | [REFERENCES.md, line 332](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md#L332) |  | “`New/Congruences/FirstOrder/DenominatorBound`” |
| Community REFERENCES.md (module listed among citations outside check) | [REFERENCES.md, line 329](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/REFERENCES.md#L329) |  | “`New/Congruences/FirstOrder/DenominatorBound`” |

### `New.Data.heightLe_liftDeterminant_ratio`

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [LiftVolumeHeight.lean, lines 722-729](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L722-L729) | “The cost of one lift” |  |
| Sernau INDEX.md (module label) | [INDEX.md, line 64](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/INDEX.md#L64) | “cost of one lift” |  |
| Community INDEX.md (module label) | [INDEX.md, line 64](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/INDEX.md#L64) | “cost of one lift” |  |
| Sernau CONTENTS.md (module label) | [CONTENTS.md, line 324](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/CONTENTS.md#L324) | “one lift” |  |
| Community CONTENTS.md (module label) | [CONTENTS.md, line 322](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/CONTENTS.md#L322) | “one lift” |  |
| nasqret compact notes, related `Data.heightLe_liftVolume_ratio` | [lift-volume-height.pdf, p. 2 (not on p. 28)](https://github.com/nasqret/riemann-rev/blob/b44615af90e35c91d20138ca96b43fed674b274a/writeup/browse/notes/lift-volume-height.pdf#page=2) | “the height of a ratio of lift volumes” |  |
| Sernau REFERENCES.md (module listed among citations outside check) | [REFERENCES.md, line 350](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md#L350) |  | “`New/OneLift/LiftVolumeHeight`” |
| Community REFERENCES.md (module listed among citations outside check) | [REFERENCES.md, line 347](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/REFERENCES.md#L347) |  | “`New/OneLift/LiftVolumeHeight`” |

### `New.Exchange.exchange_identity`

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [TheoremForPartners.lean, lines 1041-1051](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1041-L1051) | “the theta integral of `(x, Φ)` over `[U(V)]` is `c` times that of `(v, Ψ)`” |  |
| Sernau INDEX.md (module label) | [INDEX.md, line 59](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/INDEX.md#L59) | “matched functions” |  |
| Community INDEX.md (module label) | [INDEX.md, line 59](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/INDEX.md#L59) | “matched functions” |  |
| Sernau CONTENTS.md (module label) | [CONTENTS.md, line 292](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/CONTENTS.md#L292) | “matched functions” |  |
| Community CONTENTS.md (module label) | [CONTENTS.md, line 290](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/CONTENTS.md#L290) | “matched functions” |  |
| Sernau GUIDE.md | [GUIDE.md, line 60](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md#L60) | “complementary rank” |  |
| Community GUIDE.md | [GUIDE.md, line 84](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/GUIDE.md#L84) | “complementary rank” |  |
| nasqret compact notes, related `exchange_theorem` | [exchange-theorem.pdf, p. 3 (not on p. 31)](https://github.com/nasqret/riemann-rev/blob/b44615af90e35c91d20138ca96b43fed674b274a/writeup/browse/notes/exchange-theorem.pdf#page=3) | “Theorem 1 (the exchange theorem)” |  |
| Sernau REFERENCES.md (Erez; module citation; work found, no place given) | [REFERENCES.md, line 76](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md#L76) |  | “Erez” |
| Community REFERENCES.md (Erez; module citation; compared, place confirmed) | [REFERENCES.md, line 75](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/REFERENCES.md#L75) |  | “1.1” |
| Sernau REFERENCES.md (Gan–Qiu–Takeda; module citation; work found, no place given) | [REFERENCES.md, line 91](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md#L91) |  | “Gan–Qiu–Takeda” |
| Community REFERENCES.md (Gan–Qiu–Takeda; module citation; compared, place confirmed) | [REFERENCES.md, line 91](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/REFERENCES.md#L91) |  | “8.1(ii)” |
| Sernau REFERENCES.md (Snitz; module citation; work found, no place given) | [REFERENCES.md, line 216](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md#L216) |  | “Snitz” |
| Community REFERENCES.md (Snitz; module citation; compared, place confirmed) | [REFERENCES.md, line 215](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/REFERENCES.md#L215) |  | “Main Theorem” |

### `CategoryTheory.IsGrothendieckAbelian.enoughInjectives`

**No external label found.** In-source docstring, [EnoughInjectives.lean, lines 378-378](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/CategoryTheory/Abelian/GrothendieckCategory/EnoughInjectives.lean#L378-L378):

```lean
/-- A Grothendieck abelian category has enough injectives. -/
```

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Mathlib declaration docstring | [EnoughInjectives.lean, lines 378-380](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/CategoryTheory/Abelian/GrothendieckCategory/EnoughInjectives.lean#L378-L380) | “A Grothendieck abelian category has enough injectives.” |  |

### `New.Variety.ThetaNull.nonempty_universalFamily`

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [UniversalFamily.lean, lines 496-503](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Shimura/ThetaModuli/UniversalFamily.lean#L496-L503) | “Existence of the universal family.” |  |
| Sernau INDEX.md (module label) | [INDEX.md, line 309](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/INDEX.md#L309) | “theta-null embedding” |  |
| Community INDEX.md (module label) | [INDEX.md, line 306](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/INDEX.md#L306) | “theta-null embedding” |  |
| Sernau CONTENTS.md (module label) | [CONTENTS.md, line 1080](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/CONTENTS.md#L1080) | “theta family” |  |
| Community CONTENTS.md (module label) | [CONTENTS.md, line 1088](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/CONTENTS.md#L1088) | “theta family” |  |
| Sernau REFERENCES.md (Mumford, equations defining abelian varieties II; module citation; place confirmed at second hand) | [REFERENCES.md, line 171](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md#L171) |  | “Mumford” |
| Community REFERENCES.md (Mumford, equations defining abelian varieties II; module citation; place confirmed at second hand) | [REFERENCES.md, line 171](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/REFERENCES.md#L171) |  | “Mumford” |
| Sernau REFERENCES.md (Mumford, equations defining abelian varieties I; module citation; work found, no place given) | [REFERENCES.md, line 173](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md#L173) |  | “Mumford” |
| Community REFERENCES.md (Mumford, equations defining abelian varieties I; module citation; work found, no place given) | [REFERENCES.md, line 173](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/REFERENCES.md#L173) |  | “Mumford” |

### `New.exists_length_shaOdd_le`

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [OddSha.lean, lines 635-645](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Cyclotomic/OddSha.lean#L635-L645) | “an upper bound for the length at finite level” |  |
| Sernau INDEX.md (module label) | [INDEX.md, line 95](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/INDEX.md#L95) | “odd cocycle module” |  |
| Community INDEX.md (module label) | [INDEX.md, line 95](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/INDEX.md#L95) | “odd cocycle module” |  |
| Sernau CONTENTS.md (module label) | [CONTENTS.md, line 702](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/CONTENTS.md#L702) | “odd part” |  |
| Community CONTENTS.md (module label) | [CONTENTS.md, line 707](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/CONTENTS.md#L707) | “odd part” |  |
| Sernau GUIDE.md | [GUIDE.md, line 30](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md#L30) | “odd classes over cyclotomic fields” |  |
| Community GUIDE.md | [GUIDE.md, line 54](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/GUIDE.md#L54) | “odd classes over cyclotomic fields” |  |
| nasqret compact notes, topic-level Input 4 | [fit-twists.pdf, p. 16 (not on p. 23)](https://github.com/nasqret/riemann-rev/blob/b44615af90e35c91d20138ca96b43fed674b274a/writeup/browse/notes/fit-twists.pdf#page=16) | “a bound for the odd part of Tate–Shafarevich groups” |  |
| Sernau REFERENCES.md (Mazur–Wiles; module citation; work found, no place given) | [REFERENCES.md, line 29](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md#L29) |  | “Mazur” |
| Community REFERENCES.md (Mazur–Wiles; module citation; work found, no place given) | [REFERENCES.md, line 28](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/REFERENCES.md#L28) |  | “Mazur” |
| Sernau REFERENCES.md (Greither, class groups of abelian fields; module citation; compared, place confirmed) | [REFERENCES.md, line 55](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md#L55) |  | “Greither” |
| Community REFERENCES.md (Greither, class groups of abelian fields; module citation; compared, place confirmed) | [REFERENCES.md, line 53](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/REFERENCES.md#L53) |  | “Greither” |

### `New.GaloisRep.IsSplitPrimeToDisc.exists_place_above_ne`

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [QuadraticStep.lean, lines 70-73](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/QuadraticStep.lean#L70-L73) | “neither v nor its conjugate equals a or b.” |  |
| Sernau CONTENTS.md (module label) | [CONTENTS.md, line 829](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/CONTENTS.md#L829) | “prescribed splitting” |  |
| Community CONTENTS.md (module label) | [CONTENTS.md, line 834](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/CONTENTS.md#L834) | “prescribed splitting” |  |

### `New.Variety.exists_isCoefficientSystem`

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [WeightOccurs.lean, lines 629-638](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Shimura/Transfer/WeightOccurs.lean#L629-L638) | “The proof compares traces directly” |  |
| Sernau INDEX.md (module label) | [INDEX.md, line 314](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/INDEX.md#L314) | “unitary inner forms” |  |
| Community INDEX.md (module label) | [INDEX.md, line 311](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/INDEX.md#L311) | “unitary inner forms” |  |
| Sernau CONTENTS.md (module label) | [CONTENTS.md, line 1097](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/CONTENTS.md#L1097) | “Coefficient systems” |  |
| Community CONTENTS.md (module label) | [CONTENTS.md, line 1105](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/CONTENTS.md#L1105) | “Coefficient systems” |  |
| Sernau REFERENCES.md (module listed among citations outside check) | [REFERENCES.md, line 316](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md#L316) |  | “`Lib/Shimura/Transfer/WeightOccurs`*” |
| Community REFERENCES.md (module listed among citations outside check) | [REFERENCES.md, line 313](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/REFERENCES.md#L313) |  | “`Lib/Shimura/Transfer/WeightOccurs`*” |
| Sernau source literature note (Labesse; Moeglin–Waldspurger) | [WeightOccurs.lean, lines 636-638](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Shimura/Transfer/WeightOccurs.lean#L636-L638) |  | “Labesse and to Moeglin–Waldspurger” |

### `New.GaloisRep.exists_weak_baseChange`

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [OddRank.lean, lines 268-272](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/OddRank.lean#L268-L272) | “weak base change of `f` with empty exceptional set” |  |
| nasqret guide, original-archive topic-level | [proof-guide.tex, lines 627-630](https://github.com/nasqret/riemann-rev/blob/b44615af90e35c91d20138ca96b43fed674b274a/guide/proof-guide.tex#L627-L630) | “transferred by base change” |  |

### `New.GaloisRep.Attached.isLabelledAt`

**No external label found.** In-source docstring, [LabelCompatibility.lean, lines 478-491](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/LocalGlobal/LabelCompatibility.lean#L478-L491):

```lean
/-- Let the Galois representation `r` be attached to the Hecke polynomials `P` of the eigenform `f`
of weight `κ`, which has the label `c` (of degree `d`), `χ l`, `t l` at the split place `w`
(`New.HasProductLabel`), and let `A` lie above `w`. Then (a) `r` is of finite type at `A` (finite on
inertia, or potentially crystalline above `ℓ`), (b) it has the Hodge–Tate jumps of `κ`, and (c) if
`σ` has tame exponent `a` at level `d!` (`New.GaloisRep.IsTameExponent`), then
`∏ x, (X - ιℓ ((T ^ a) x))` kills the action of `σ` (`New.GaloisRep.PolyKillsAt`), the product being
over the roots `x` in `K` of `c * ∏ l, (X - x_l) ^ t l`, where `x_l = New.charName T (χ l)`.

This is local-global compatibility at tame level, away from `ℓ` and at `ℓ`, restricted to inertia at
a split place and to depth-zero types.

Clause (c) is a weak form of what this compatibility (Barnet-Lamb–Gee–Geraghty–Taylor, Caraiani)
gives together with the description of the inertial parameters of depth-zero representations of
`GL_n` (see Emerton–Gee–Herzig). -/
```

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau source literature note (Caraiani; not a REFERENCES.md association) | [LabelCompatibility.lean, lines 486-492](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/LocalGlobal/LabelCompatibility.lean#L486-L492) |  | “Barnet-Lamb–Gee–Geraghty–Taylor, Caraiani” |

### `New.GaloisRep.exists_galRep_charpoly_eq_of_forall_embedding`

**No external label found.** In-source docstring, [SeedRepresentation.lean, lines 308-316](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L308-L316):

```lean
/-- One representation from one for each embedding. Let `P w` be monic of degree `a` along the
filter `mostFrobenii E` (each nonempty open set of the Galois group has a nonempty open part whose
Frobenii have the property at almost all places).
Let the `a` jumps of `κ` at `ε` be free integers `e i` (`HasNoSmallRelations`), with
the place of `ε` in `F`. Suppose that for each embedding `τ₀` some continuous `ρ`, eventually along
those places and `F`, satisfies `IsSphericalAbove` with `OccursIn`: it is good above `w`, the jumps
of `κ` at `τ₀` occur in `ρ`, and `P w` kills its geometric Frobenii. Then one continuous `r` of rank
`a` has characteristic polynomial `P w` along `mostFrobenii E` and, eventually along `F`, exactly
the jumps of `κ`. -/
```

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [SeedRepresentation.lean, lines 308-317](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean#L308-L317) | “One representation from one for each embedding.” |  |

### `New.GaloisRep.sphericalCompat_std`

**No external label found.** In-source docstring, [AllRanks.lean, lines 454-464](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/AllRanks.lean#L454-L464):

```lean
/-- Let `E` be a CM field with Weil data (a primitive 5040th root of unity, an element ȷ, an idele α
and a splitting character υ), and let `n` be nonempty. Then `SphericalCompat E n (card n) w` holds:
for every eigenform `f` of weight `κ` on the standard definite unitary space of rank `card n`, with
Hecke polynomials `P`, some representation is attached to `P`. If `f` is spherical at `w` (fixed by
`K_w`), every representation attached to `P` satisfies `IsCompatibleAt` at each place of `Ω` over
`w`: it is unramified or crystalline there, has the jumps of `κ` in rank `card n`, and, if `w` is
split, `ιℓ` of the Hecke polynomial kills every geometric Frobenius.

A weak analogue of the Galois representations attached to conjugate self-dual cohomological cuspidal
representations of GL_n (Shin, Chenevier–Harris, Barnet-Lamb–Gee–Geraghty–Taylor): forms on definite
U(n), given Weil data, with local compatibility only at spherical places. -/
```

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau REFERENCES.md (AllRanks module; work found, no place given) | [REFERENCES.md, line 89](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md#L89) |  | “automorphic Galois representations, II” |
| Sernau REFERENCES.md (AllRanks module; work found, no place given) | [REFERENCES.md, line 194](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md#L194) |  | “some compact Shimura varieties” |
| Sernau REFERENCES.md (AllRanks module; work found, no place given) | [REFERENCES.md, line 221](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md#L221) |  | “change of weight” |
| Community REFERENCES.md (AllRanks module; compared, place confirmed) | [REFERENCES.md, line 89](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/REFERENCES.md#L89) |  | “Theorem 3.2.3 (pp. 66–67)” |
| Community REFERENCES.md (AllRanks module; work found, no place given) | [REFERENCES.md, line 194](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/REFERENCES.md#L194) |  | “some compact Shimura varieties” |
| Community REFERENCES.md (AllRanks module; work found, no place given) | [REFERENCES.md, line 220](https://github.com/leanprover-community/riemann-hypothesis/blob/60ec51a6d9b038e15970cc32f0a131a8a98a03f8/REFERENCES.md#L220) |  | “change of weight” |
| Sernau source literature note | [AllRanks.lean, lines 35-38](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/AllRanks.lean#L35-L38) |  | “Shin, Chenevier–Harris, Barnet-Lamb–Gee–Geraghty–Taylor” |

### `New.HasNoSmallRelations.exists_mem_jumps`

**No external label found.** In-source docstring, [SplitCase.lean, lines 236-238](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SplitCase.lean#L236-L238):

```lean
/-- Let `κ_h` be the entries of the weight `κ` at the infinite place of `σ`. If the `a` integers
`-∑_{j < h < a} (κ_h + 1)`, for `j < a`, form a free family (`New.HasNoSmallRelations`), then the
jumps of `κ` at `σ` contain a free family of `a` integers. -/
```

| source (the report's words) | pin | label | literature pointer (the source's attribution) |
|---|---|---|---|
| Sernau declaration docstring | [SplitCase.lean, lines 236-239](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SplitCase.lean#L236-L239) | “contain a free family of `a` integers.” |  |

## Rows that name a region, not a declaration

Held pins that the report attaches to a region or topic. They are not placed.

| what the report names | source | pin | label |
|---|---|---|---|
| `New.GaloisRep.sphericalCompat_of_odd` / `New.GaloisRep.sphericalCompat_of_split` region | Rubinstein outline, branch-level | [rh-outline.pdf, p. 41](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf#page=41) | “compatibility of Frobenius” |
| Geometric input / `New.Variety.Model.exists_galois_rep` region | nasqret guide, original-archive topic-level | [proof-guide.tex, lines 625-629](https://github.com/nasqret/riemann-rev/blob/b44615af90e35c91d20138ca96b43fed674b274a/guide/proof-guide.tex#L625-L629) | “holomorphic Lefschetz fixed-point formula” |
| `New.Variety.Model.exists_galois_rep` region | Rubinstein outline, topic-level | [rh-outline.pdf, p. 41](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf#page=41) | “Shimura varieties and p-adic Hodge theory” |
| Selmer/twist side region | nasqret tour, related compact `exists_anticyclotomic_twist` | [tour.pdf, p. 44 (not on p. 60)](https://github.com/nasqret/riemann-rev/blob/b44615af90e35c91d20138ca96b43fed674b274a/writeup/paper/tour.pdf#page=44) | “Short Selmer groups after one twist” |
| Automorphic realization | Askianakis G04, original-archive topic-level | [2612.00887v1, p. 20](https://arxiv.org/pdf/2612.00887v1#page=20) | “local specifications” |
| Galois attachment / local compatibility | Askianakis G05, original-archive topic-level | [2612.00887v1, p. 20](https://arxiv.org/pdf/2612.00887v1#page=20) | “compare it place by place” |
| Weight-correction/congruence region | Askianakis G06, original-archive topic-level | [2612.00887v1, p. 20](https://arxiv.org/pdf/2612.00887v1#page=20) | “pass between automorphic weights” |
| Large-image region | Askianakis G07, original-archive topic-level | [2612.00887v1, p. 20](https://arxiv.org/pdf/2612.00887v1#page=20) | “a large Galois image” |
| Duality/cohomology region | Askianakis G08, original-archive topic-level | [2612.00887v1, p. 20](https://arxiv.org/pdf/2612.00887v1#page=20) | “global cohomology group by duality” |
| Base-change region | Askianakis G51, original-archive topic-level | [2612.00887v1, p. 21](https://arxiv.org/pdf/2612.00887v1#page=21) | “transfer automorphic information between fields” |

## The pin check

152 rows with 155 pins. Rows (by their first pin): 151 match, 1 not found. All pins: 154 match, 1 not found.
"Match" reads runs of white space and line breaks as one space and folds nothing else.

Rows that did not hold at their pin:

- report line 168, Galois-representation region, “The automorphic foundation”: not found at lines 598-635 of [proof-guide.tex](https://github.com/nasqret/riemann-rev/blob/b44615af90e35c91d20138ca96b43fed674b274a/guide/proof-guide.tex#L596-L635); the words are at line 597; the pin's written lines and its link differ

9 PDF pins name several pages and the quote is on only some of them (it counts as held):

- report line 159, “integral forms are long”: on p. 11, not on p. 59
- report line 161, “ratio of lift volumes”: on p. 60, not on p. 38, 39, 40
- report line 163, “fit families exist”: on p. 42, not on p. 60
- report line 168, “The automorphic foundation”: on p. 9, not on p. 10
- report line 171, “Short Selmer groups after one twist”: on p. 44, not on p. 60
- report line 178, “Theorem 1 (the exchange theorem)”: on p. 3, not on p. 31
- report line 179, “the height of a ratio of lift volumes”: on p. 2, not on p. 28
- report line 180, “the denominator of the projection to lifts”: on p. 3, not on p. 25
- report line 181, “a bound for the odd part of Tate–Shafarevich groups”: on p. 16, not on p. 23

## The listed sha256 values

65 listed: 53 equal, 12 not fetched.

- not fetched: `JustRH/sec2_criterion.tex`
- not fetched: `JustRH/sec10_chain_divisibility.tex`
- not fetched: `JustRH/sec11_integral_lifts.tex`
- not fetched: `JustRH/sec12_inert_gain.tex`
- not fetched: `JustRH/sec13_period_slopes.tex`
- not fetched: `JustRH/sec15_heights.tex`
- not fetched: `JustRH/sec17_twisted_defect.tex`
- not fetched: `JustRH/sec18_assembly.tex`
- not fetched: `JustRH/docs/Lean_Pinning_Ledger_Sernau.md`
- not fetched: `https://arxiv.org/src/2612.00887v1/anc/operations.csv`
- not fetched: `JustRH-Lean/JustRHLean/Criterion.lean`
- not fetched: `JustRH-Lean/JustRHLean.lean`

## Claude Code’s notes added after the tool run

The receipt's sha256 for this file is that of the tool's own output, as committed just before these notes.

- **Claude Code’s AI check of Dot’s exact quotations and locations:** 154 of 155 pins hold as exact quotations. The one that does not is the source-file
  pin of report line 168: it writes lines 598-635, its link says 596-635, and the words are at line 597, inside the
  link's range and just above the written one. The row's second pin, PDF page 9, holds.
- **The trunk:** ten of the declarations are on our trunk. `New.Variety.Model.exists_galois_rep`, which the report
  lists as the requested endpoint past the last step holding at least half, is not.
- "No external label found" in the table means no held label pinned outside the Lean source files. Literature
  pointers are not counted as labels; `New.GaloisRep.Attached.isLabelledAt` and `New.GaloisRep.sphericalCompat_std`
  have pointers and no outside label.
- This is about the rows the report gives. We did not search the sources for further labels, so "no external label
  found" is not a statement that none exists.
- The report's own offshoot selection (its section "Dot's derivation, unverified") was not rerun.
- Twelve listed files were not fetched: eight JustRH section files and its pinning ledger, the two JustRH-Lean files,
  and the arXiv ancillary CSV, which is blocked to our tools. Three further JustRH section files and `main.pdf` were
  fetched for the `open-steps` job and their listed values are equal.
- Sources downloaded on 5 December are in `D:/l5-pins/` with `fetch-record.json`; Sernau's files are read from
  `D:/grh-lean-check/` at `72fead10`. Nothing was built.
