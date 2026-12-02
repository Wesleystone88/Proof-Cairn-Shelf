# The spine of Sernau's readable edition

**A region is structure, not a mathematical argument.** It says which declarations every route from the top passes through. A large region is not by itself an important idea, and nothing here checks the mathematics. All of this is descriptive; I predicted nothing (Codex's prospective guesses are compared in the last section).

Run 2 December 2026 on the readable edition of the proof (lsernau/grh-lean `72fead10…`, folder `grh`, Lean v4.35.0, Mathlib `56a00585…`), built on this machine (`results/sernau-check.md` on branch `sernau-check`). Index of its export: `D:\sernau-export\index`, fingerprint `d852456763f84224e2d684570f1bfeb7da29425340ec4194a4393bb74197c8b9`. Made with `tools/spine_fast.py` (the C walker) from `riemannHypothesis`, with `--tree`; the tree is `D:\sernau-spine\spine-sernau-tree.md` (16,993,107 bytes, on this machine only); the part below `New.grh` by `tools/spine_below.py` (it is on `main`, not on this branch's older base; that tool needs a parent, so it cannot start at the top); the rest read from the tree. Modules by `tools/lean/ModuleOf.lean` run in this environment (`D:\sernau-spine\sernau-modules.tsv`: 861,750 constants from 11,779 modules, 71,219,901 bytes, no collision). The brute-force check of the dominator tree was not run on this tree.

## Size

| | |
|---|---|
| Declarations reached, not counting the top | 216,558 |
| Children of the top in the spine | 28,777 |
| Depth of the spine | 36 |
| Names used but not defined in the export | none |

By the module that defines each declaration's name (the top included, 216,559 in all; every name was found in the module list):

| Source | Declarations | Share |
|---|---|---|
| Mathlib | 158,279 | 73.09% |
| Other packages (Batteries, Aesop, Qq, ...) | 210 | 0.10% |
| Lean core (Init, Std, Lean) | 8,779 | 4.05% |
| src/Lib | 30,322 | 14.00% |
| src/New | 18,965 | 8.76% |
| src/Main and Statements | 4 | 0.00% |

The readable edition's own code (`src/Lib`, `src/New`, `Main`, `Statements`) is 49,291 declarations, 22.8% of what the top reaches; the rest is Mathlib, its packages and Lean's core. For comparison, the original export reaches 1,468,389 declarations.

## The top's children, and the trunk

`riemannHypothesis` has 28,777 children in the spine; their regions add up to 216,558. The largest:

| Region | Share | Name |
|---|---|---|
| 163,622 | 75.56% | `New.grh` |
| 327 | 0.15% | `ApproximatesLinearOn.norm_fderiv_sub_le` |
| 221 | 0.10% | `intervalIntegral.sub_le_integral_of_hasDeriv_right_of_le` |
| 214 | 0.10% | `Complex.integral_boundary_rect_eq_zero_of_differentiable_on_off_countable` |
| 201 | 0.09% | `ContinuousMap.starSubalgebra_topologicalClosure_eq_top_of_separatesPoints` |
| 184 | 0.08% | `Cardinal.exists_infinite_fiber` |
| 145 | 0.07% | `OrthonormalBasis.volume_parallelepiped` |
| 92 | 0.04% | `intervalIntegral.integrableOn_deriv_of_nonneg` |

`New.grh` (in `New/Reduction/OneSidedBound.lean`) holds 75.56%; every other child is under 0.2%.

**Trunk**, by the rule of `spine-rh-below.md` (from the top's largest child, follow the child with the largest region while it holds at least half of its parent's region):

| Step | Region | Of the whole | Name | Module |
|---|---|---|---|---|
| 1 | 163,622 | 75.56% | `New.grh` | `New.Reduction.OneSidedBound` |
| 2 | 142,284 | 65.70% | `New.eventually_primeRemainder_le_rpow` | `New.Reduction.OneSidedBound` |
| 3 | 141,994 | 65.57% | `New.eventually_primeRemainder_natCast_le` | `New.Reduction.OneSidedBound` |
| 4 | 92,275 | 42.61% | `New.Data.primeRemainder_le` | `New.Reduction.OneSidedBound` |
| 5 | 92,147 | 42.55% | `New.star_inequality` | `New.Reduction.MainInequality` |
| 6 | 54,710 | 25.26% | `New.Data.integral_forms_long` | `New.Determinant.Twist.LongForms` |
| 7 | 49,424 | 22.82% | `New.Data.exists_hasSmallRatios_heightLe_liftDeterminant_div` | `New.Determinant.Twist.LongForms` |
| 8 | 45,792 | 21.15% | `New.exists_isRegularFamily` | `New.Congruences.FitTwistsExist` |
| 9 | 44,632 | 20.61% | `New.Selmer.exists_mFoldTwist_hasDenominatorsLe` | `New.Congruences.FitTwistsExist` |
| 10 | 32,974 | 15.23% | `New.GaloisRep.sphericalCompat_of_odd` | `Lib.GaloisRep.Main.OddRank` |
| 11 | 32,693 | 15.10% | `New.GaloisRep.sphericalCompat_of_split` | `Lib.GaloisRep.Main.SplitCase` |
| 12 | 32,106 | 14.83% | `_private.Lib.GaloisRep.Main.SplitCase.0.New.GaloisRep.exists_rep_of_free_weight` | `Lib.GaloisRep.Main.SplitCase` |
| 13 | 32,096 | 14.82% | `New.GaloisRep.exists_rep_of_cuspidal_type` | `Lib.GaloisRep.Main.SeedRepresentation` |
| 14 | 31,880 | 14.72% | `_private.Lib.GaloisRep.Main.SeedRepresentation.0.New.GaloisRep.exists_padicRep_of_cuspidal_type_at_embedding` | `Lib.GaloisRep.Main.SeedRepresentation` |
| 15 | 31,114 | 14.37% | `_private.Lib.GaloisRep.Main.SeedRepresentation.0.New.GaloisRep.exists_padicRep_of_pel` | `Lib.GaloisRep.Main.SeedRepresentation` |

It stops at step 15: the largest of the 4,980 children of `exists_padicRep_of_pel` is `New.Variety.Model.exists_galois_rep`, region 13,708, 44.06% of its parent. (Full output of the tool: `D:\sernau-spine\below-grh.md`; its step numbers start at `New.grh` as step 0.)

## Regions of at least 1%, three levels

Counting `riemannHypothesis` as level 0: level 1 is `New.grh` (163,622; 75.56%), level 2 `New.eventually_primeRemainder_le_rpow` (142,284; 65.70%), level 3 `New.eventually_primeRemainder_natCast_le` (141,994; 65.57%). Taking the tool's own levels below `New.grh` it lists three regions, at 65.70%, 65.57% and 42.61% (`New.Data.primeRemainder_le`), all on the trunk. **No region off the trunk reaches 1% of the whole within those levels**: the largest off-trunk child of `New.grh` is `OpenPartialHomeomorph.contDiffAt_symm` with 316 declarations (0.15%).

## The GUIDE's named results

The GUIDE omits the prefix `New.` and writes `D.` for the namespace; each name was matched as `New.<name>` or any tree name ending in `.<name>`. Exactly one tree name matched each (checked in the script):

| GUIDE name | Matched full name | Module | Region | Share | Spine depth | Hangs from | On the trunk |
|---|---|---|---|---|---|---|---|
| `span_short_integralRamified_eq_top` (Theorem A) | `New.Data.span_short_integralRamified_eq_top` | `New.Reduction.ShortAndEnough` | 108 | 0.05% | 6 | `New.star_inequality` | no |
| `indexLe_normalizedPoincare` (Theorem A) | `New.Data.indexLe_normalizedPoincare` | `New.Reduction.ShortAndEnough` | 19 | under 0.01% | 6 | `New.star_inequality` | no |
| `enough_forms` (Theorem B) | `New.Data.enough_forms` | `New.Reduction.ShortAndEnough` | 912 | 0.42% | 6 | `New.star_inequality` | no |
| `integral_forms_long` (Theorem C) | `New.Data.integral_forms_long` | `New.Determinant.Twist.LongForms` | 54,710 | 25.26% | 6 | `New.star_inequality` | yes |
| `star_inequality` (star inequality) | `New.star_inequality` | `New.Reduction.MainInequality` | 92,147 | 42.55% | 5 | `New.Data.primeRemainder_le` | yes |

Declarations of `src/New/Reduction/MainInequality.lean` and `OneSidedBound.lean` that the top reaches (named from the module list; helper names such as `._proof_1_1` and `.match_1_1` left out):

| Name | Module | Region | Share | On the trunk |
|---|---|---|---|---|
| `New.star_inequality` | `New.Reduction.MainInequality` | 92,147 | 42.55% | yes |
| `New.grh` | `New.Reduction.OneSidedBound` | 163,622 | 75.56% | yes |
| `New.eventually_primeRemainder_le_rpow` | `New.Reduction.OneSidedBound` | 142,284 | 65.70% | yes |
| `New.eventually_primeRemainder_natCast_le` | `New.Reduction.OneSidedBound` | 141,994 | 65.57% | yes |
| `New.Data.primeRemainder_le` | `New.Reduction.OneSidedBound` | 92,275 | 42.61% | yes |
| `New.eventually_exists_data_scales` | `New.Reduction.OneSidedBound` | 290 | 0.13% | no |
| `New.eventually_abs_primeRemainder_exp_le` | `New.Reduction.OneSidedBound` | 29 | 0.01% | no |
| `New.dvd_two_mul_succ_and_not_dvd_succ` | `New.Reduction.OneSidedBound` | 4 | under 0.01% | no |
| `New.natFloor_rpow_le_two_mul_rpow` | `New.Reduction.OneSidedBound` | 1 | under 0.01% | no |
| `New.primeRemainder_sub_primeRemainder_floor_le` | `New.Reduction.OneSidedBound` | 1 | under 0.01% | no |

`MainInequality.lean` defines 15 constants, 5 of them reached (`star_inequality` and four auxiliary lemmas); `OneSidedBound.lean` defines 28, 21 reached.

## Codex's prospective map (`..\codex-lane\map\editions.md`, written before this run, not edited)

For each guess: **supports** (the spine shows what the guess said), **contradicts**, or **says nothing**. Guesses are about the original's entrances, so where they name a place in the readable edition I judge only that place. "Declarations in a module" below means nodes of the tree whose name is defined in that module; their regions nest and are not added.

| Codex's guess (strength) | What this spine shows | Verdict |
|---|---|---|
| 0. `rhOfAll`, 96.51% ↔ `Main.lean` using `New/Main` (Strong) | `riemannHypothesis` (module `Main`) has one large child, `New.grh`, 75.56%, directly; every other child is under 0.2%. The tree shows no region from `New.Main`. | **Supports** that one entrance holds nearly everything; **says nothing** about `New/Main` itself. |
| 1. `allChi`, 96.36% ↔ `New/Reduction/OneSidedBound.grh` (Strong) | The entrance is `New.grh`, defined in `New.Reduction.OneSidedBound`. | **Supports**, exactly. |
| 2. `everyCharacter` ↔ boundary `LFunction_ne_zero_of_primeRemainder_le` feeding `grh` (Strong for scope) | `New.LFunction_ne_zero_of_primeRemainder_le` (module `New.Reduction.Zeros.Criterion`) is a child of `New.grh`, region 299, 0.14%. It is not on the trunk. The large region lies under `New.eventually_primeRemainder_le_rpow` (142,284), also a child of `New.grh`. | **Supports** that `grh` uses it. **Contradicts** it as the entrance of a large region: the big region is elsewhere. |
| 3. `everyCharacter_of_row`, 66.96% ↔ transition to `New/Reduction/MainInequality` and `OneSidedBound` (Weak) | Trunk steps 2 to 5 are `eventually_primeRemainder_le_rpow`, `…natCast_le`, `Data.primeRemainder_le` (all `OneSidedBound`), then `star_inequality` (`MainInequality`, 92,147, 42.55%). | **Supports** (the trunk passes through exactly these two files). |
| 4. `every_character_of_literature_of_vWin`, 57.85% ↔ inputs at `MainInequality`, possibly `New/Congruences` (Weak) | Below `star_inequality` the trunk goes to `New.Determinant.Twist.LongForms` (25.26%), then `New.Congruences.FitTwistsExist` (steps 8 and 9 of the trunk table above, 21.15% and 20.61%), then `Lib.GaloisRep.Main.OddRank` and `SplitCase` (15.2%). | **Supports** that `New/Congruences` is on the trunk; the route to it is through `Determinant/Twist`, which the guess did not mention. |
| 5. `…theta_integrals_local_matching`, 37.00% ↔ `New/Determinant/Exchange` (Strong for the ingredient) | `New.Determinant.Twist.LongForms` holds trunk steps 6 and 7 (`integral_forms_long`, 25.26%). `New.Determinant.Exchange` has 633 declarations in the tree; its largest region is `New.Exchange.exchange_identity`, 2,155 (0.99%), at depth 7. | **Supports weakly**: the `Determinant` directory is on the trunk, but the trunk goes through `Twist/LongForms`, not `Exchange`. `Exchange` is present with a small region. |
| 6. `nonempty_hyps_definite_side_of_closed_bound`, 30.76% ↔ `New/UpperBound` and `New/Reduction/ShortAndEnough` (Weak) | `New.UpperBound` has 4,117 declarations in the tree, largest region `New.Data.exists_err_gaugeLe_compositeLift` 2,057 (0.95%), depth 6; none on the trunk. `ShortAndEnough` has 64, largest `enough_forms` 912. | **Says nothing** to support a large region there: both exist, neither holds a large one. |
| Delta's largest child ↔ `Lib/LocalGL/Iwahori/SphericalExponents` (Strong for the local input) | `Lib.LocalGL.Iwahori` has 402 declarations; the largest region is `New.IsExponent.eq_zero_of_eq_zero_on_spherical`, 80, in `SphericalExponents`. | **Supports that it is used**; its region is small (0.04%). |
| `galoisLocalGlobalStrong_recParameter`, 6.48% ↔ `Lib/GaloisRep/LocalGlobal/LabelCompatibility` or `IwahoriCompatibility` (Strong for topic) | `Lib.GaloisRep.LocalGlobal` has 107 declarations; the largest region is `local_global_of_eigencharacter` (in `IwahoriCompatibility`), 194 (0.09%), depth 10. | **Supports that it is present**; no large region. |
| `…v_window_of_depth_zero_residual_bc_cm`, 6.25% ↔ `Lib/GaloisRep/BaseChange` (Weak) | `Lib.GaloisRep.BaseChange`: 531 declarations, largest region `exists_isWeakBaseChange_of_matching` 456 (0.21%). | **Supports that it is present**, small. |
| `…v_window_of_automorphy_csd_ss_mono_odd`, 6.24% ↔ `Lib/GaloisRep/Main/OddRank` (Weak) | On the trunk: `New.GaloisRep.sphericalCompat_of_odd` in `OddRank`, 32,974 (15.23%). | **Supports** the place; the size is much larger than a "Weak" guess would suggest. |
| `galoisRepresentations_of_thetaLift`, 6.19% ↔ `Lib/GaloisRep/Main/ThetaLift` (Strong for topic) | `ThetaLift`: 35 declarations in the tree, largest `exists_theta_lift_heckePoly` 46. | **Supports that it is present**, small. |
| `geometric_realization_of_weight_one`, 5.41% ↔ `Lib/Shimura/Eigenspace` (Weak) | `Lib.Shimura.Eigenspace`: 26 declarations, largest `New.Variety.Model.exists_galois_rep`, 13,708 (6.33%), depth 16 (the child where the trunk stops). | **Supports** the place, and it is a large region. |
| `topCovolSlim2_use_alt_alt`, 5.50% ↔ `New/Reduction/Lattices/TwistedLattice` and Theorem C (Weak) | `TwistedLattice`: 103 declarations, largest `covolume_add_index_nonneg` 72. Theorem C, `integral_forms_long` (in `Determinant/Twist/LongForms`), is trunk step 6, 25.26%. | **Contradicts** `TwistedLattice` as holding the large region; **supports** that Theorem C is a large entrance. |
| `v_window_of_row`, `automorphic_window_of_inputs`, `v_window_of_literal_automorphy_n` ↔ `New/Congruences`, `Lib/GaloisRep/Main` (Weak) | `New.Congruences`: 3,158 declarations, largest region `exists_isRegularFamily` 45,792 (21.15%), trunk step 8. `Lib.GaloisRep.Main`: 571, largest 32,974 (15.2%), trunk. | **Supports**. |
| `geoOne_holds`, `steps_holds`, `vwin_of_hypotheses_H_E_alt` (None) | Nothing to compare. | **Says nothing**, as the guess did. |
| Theorem A and Theorem B ↔ "None for separate entrances" | `span_short_integralRamified_eq_top` 108, `indexLe_normalizedPoincare` 19, `enough_forms` 912: all three are small children of `star_inequality` at depth 6, none on the trunk. | **Supports**: no separate large entrance in the readable edition either (this is about the readable edition; the guess was about the original's names). |
| Theorem C ↔ Weak (covolume row) | `integral_forms_long`: 54,710, 25.26%, trunk step 6. | **Supports** that C is a large entrance. |
| `star_inequality` ↔ None for separate entrances | `star_inequality`: 92,147, 42.55%, trunk step 5, in `MainInequality`. | **Says nothing** about the original; in the readable edition it is a large entrance. |
| Theta derivatives, vacuum, sharpness; Bessel and frames; seesaw and grid turns; first-order ties, Selmer, crystalline (None) | Not looked for: these are clauses inside regions, and the guess predicts no separate entrance. | **Says nothing.** |

I did not check any guess by deleting declarations (brute force). "Present" means the names exist in the tree.
