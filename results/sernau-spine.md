# The spine of Sernau's readable edition

**A region is structure, not a mathematical argument.** It says which declarations every route from the top to another declaration passes through. A large region is not by itself an important idea, and nothing here checks the mathematics. All of this is descriptive; I predicted nothing (Codex's prospective guesses are compared in the last section).

Run 2 December 2026 on the readable edition of the proof (lsernau/grh-lean `72fead10…`, folder `grh`, Lean v4.35.0, Mathlib `56a00585…`), built on this machine (`results/sernau-check.md` on branch `sernau-check`). Index of its export: `D:\sernau-export\index`, fingerprint `d852456763f84224e2d684570f1bfeb7da29425340ec4194a4393bb74197c8b9`. Made with `tools/spine_fast.py` (the C walker) from `riemannHypothesis`, with `--tree`; the tree is `D:\sernau-spine\spine-sernau-tree.md` (16,993,107 bytes, on this machine only); the part below `New.grh` by `tools/spine_below.py` (that tool needs a parent, so it cannot start at the top); the rest read from the tree. Modules by `tools/lean/ModuleOf.lean` run in this environment (`D:\sernau-spine\sernau-modules.tsv`: 861,750 constants from 11,779 modules, 71,219,901 bytes, no collision). The brute-force check of the dominator tree was not run on this tree.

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

**Rescored on 2 December 2026 after Codex's review C18.** My first table judged some guesses by region size, trunk membership or a forecast of absence. C12 made none of those forecasts. Its own words: "Every correspondence is a guess. **Strong** means the name and the readable documents identify the same specific operation or endpoint. **Weak** means the texts point to a topic but allow another construction. **None** means the words cannot select a counterpart" (map line 5), and the prediction "concerns the mathematical role of an entrance. It makes no prediction of equal Lean types, immediate parents, file sizes or region percentages in the rewriting" (map line 3). So the verdict below is only about the proposed **place** (is it there, and reached?) and, where the names settle it, the proposed role. Sizes are kept in their own column as observations; they score nothing.

Verdicts: **place supported** (the named declaration or module is reached from `riemannHypothesis`); **exact** (the named file and declaration are the thing); **not scored** (the map proposed no counterpart, or what is left of the guess is a role or correspondence that names alone cannot settle). A name being present does not identify it with the original's declaration.

| Map line: original (strength) | The map's clause | What this run observes | Verdict | Sizes (observation only) | Where I stand against C18 |
|---|---|---|---|---|---|
| 11: row 0, `rhOfAll` (Strong) | "`Main.lean` using `New/Main`" | `riemannHypothesis` (module `Main`) directly uses `New.grh` and `New.zeta_zeros_on_line` (module `New.Main`). Four declarations of `New.Main` are reached: see below. | place supported, both parts | `New.grh` 75.56%; the largest `New.Main` region 8 | Agree. My first table said the tree showed no region from `New.Main`: that was **false**. "One entrance holds nearly everything" was not the guess. |
| 12: row 1, `allChi` (Strong) | "`New/Reduction/OneSidedBound.grh`" | `New.grh` is in `New.Reduction.OneSidedBound`. | exact | 163,622 | Agree. |
| 13: row 2, `everyCharacter` (Strong for scope) | "The candidate proof boundary is `LFunction_ne_zero_of_primeRemainder_le` feeding `grh`"; "it gives no way to distinguish the original wrappers on the readable spine" | `New.grh` uses `New.LFunction_ne_zero_of_primeRemainder_le` directly (checked in the index, not only read from the spine). | place supported | its region is 299 (0.14%) | Agree: I withdraw "contradicts". A small region says nothing against a guess about a boundary. |
| 14: row 3, `everyCharacter_of_row` (Weak) | "The transition from data-dependent estimates to `New/Reduction/MainInequality` and `OneSidedBound`" | Both modules are reached and the trunk runs through them. | place supported; the wrapper's correspondence not scored | | Agree. |
| 15: row 4, `…_of_vWin` (Weak) | "The inputs gathered at `New/Reduction/MainInequality`, with a possible arithmetic input from `New/Congruences`"; "no definition translating `vWin`" | Both are reached. | place supported; `vWin` not scored | | Agree. That the trunk passes `Determinant/Twist` first neither helps nor hurts. |
| 16: row 5, `…theta_integrals_local_matching` (Strong for the ingredient) | "This predicts an exchange/matching component" in `New/Determinant/Exchange` | `New.Determinant.Exchange` is reached; it holds `New.Exchange.exchange_identity`. | place supported | 633 declarations; `exchange_identity` 2,155, 0.9951% (below 1%) | Agree: I withdraw "supports weakly". The trunk's route through `Twist/LongForms` does not lower a role guess. |
| 17: row 6, definite side (Weak) | "look first at `New/UpperBound` … and `New/Reduction/ShortAndEnough`"; "No unique A/B/C assignment" | Both are reached. | place supported; whether they play the closed-bound role not scored | largest regions 2,057 and 912 | Agree: "says nothing to support a large region" judged a size the map did not predict. |
| 25: delta's largest child (Strong for the local input) | "`Lib/LocalGL/Iwahori/SphericalExponents`"; "no matching claim here about the final nonempty package" | Reached. | place supported | largest region 80 | Agree. |
| 34: `galoisLocalGlobalStrong_recParameter` (Strong for topic) | "`Lib/GaloisRep/LocalGlobal/LabelCompatibility` or `IwahoriCompatibility`" | `Lib.GaloisRep.LocalGlobal` is reached, with `local_global_of_eigencharacter` in `IwahoriCompatibility`. | place supported | 194 | Agree. |
| 35: `UpperTheory.One.vwin_of_row` (Weak) | "`New/Congruences/GaloisRepresentations` or the rows of `New/UpperBound/Objects`" | Both modules are reached (311 and 1,305 declarations in the tree). | place supported; which of the two not scored | | Agree: these three window guesses had separate scopes; I had bundled them, and misspelled this name. |
| 36: `…automorphic_window_of_inputs` (Weak) | "`New/Congruences` with the eigenform inputs in `Lib/GaloisRep`" | Both are reached. | place supported; correspondence not scored | `New.Congruences` largest region 45,792 | Agree. |
| 37: `…depth_zero_residual_bc_cm` (Weak) | "`Lib/GaloisRep/BaseChange`" | Reached. | place supported | largest region 456 | Agree. |
| 38: `…v_window_of_literal_automorphy_n` (Weak) | "`Lib/GaloisRep/Main` and its use in `New/Congruences/GaloisRepresentations`" | Both are reached. | place supported; correspondence not scored | | Agree. |
| 39: `…v_window_of_automorphy_csd_ss_mono_odd` (Weak) | "the odd-rank eigenform Galois input in `Lib/GaloisRep/Main/OddRank`" | `New.GaloisRep.sphericalCompat_of_odd`, in `OddRank`, is reached. | place supported | 32,974 (15.23%), on the trunk | Agree: "Weak" meant ambiguity, so the size is neither a surprise nor a confirmation. |
| 40: `galoisRepresentations_of_thetaLift` (Strong for topic) | "`Lib/GaloisRep/Main/ThetaLift`" | Reached. | place supported | 35 declarations | Agree. |
| 41, 42, 45: `geoOne_holds`, `vwin_of_hypotheses_H_E_alt`, `steps_holds` (None) | the words select no counterpart | nothing to compare | not scored | | Agree. |
| 43: `topCovolSlim2_use_alt_alt` (Weak) | "`New/Reduction/Lattices/TwistedLattice` and Theorem C in `New/Determinant/Twist/LongForms`" | Both are reached. | places supported; the shared quantity not scored | `TwistedLattice` largest region 72; `integral_forms_long` 54,710 (25.26%) | Agree: I withdraw "contradicts". |
| 44: `geometric_realization_of_weight_one` (Weak) | "`Lib/Shimura/Eigenspace` cuts Galois representations out of Hecke eigenspaces" | Reached. | place supported; weight one not scored | `exists_galois_rep` 13,708 (6.33%) | Agree: the size identifies nothing about weight one. |
| 26: delta's other children (None) | the available list names only the largest | not looked for | not scored | | Agree. |
| 51: Theorems A and B (None for separate entrances) | "No ranked name specifies short integral Poincaré forms or a spanning second moment" (about the original's names) | In the readable edition they are named declarations under `star_inequality`. | not scored | 108, 19 and 912 | Agree: small readable regions cannot confirm that nothing could be identified among the original's names. I withdraw "supports". |
| 52: Theorem C (Weak) | "The covolume row above suggests a common quantity" | `integral_forms_long` is reached. | place as in row 43; the common quantity not scored | 25.26% | Agree. |
| 53: `star_inequality` (None) | no specific large-row label | present in the readable edition | not scored | 42.55% | Agree. |
| 54 to 56: theta derivatives; seesaw and grid turns; Selmer and crystalline clauses (None) | no large original name | not looked for; C12 allowed them deeper in the original graph | not scored | | Agree. |

I found no row where I disagree with C18. I did not check any guess by deleting declarations (brute force).

### The four reached declarations of `New.Main`

"Parent" is the immediate dominator in the spine: the closest other declaration to the target that every route from `riemannHypothesis` to the target passes through. In general it need not use the target directly; here I checked the index: `riemannHypothesis` uses `New.zeta_zeros_on_line` directly, and that theorem uses the three auxiliary lemmas directly.

| Declaration | Region | Parent | Depth |
|---|---|---|---|
| `New.zeta_zeros_on_line` | 8 | `riemannHypothesis` | 1 |
| `New.zeta_zeros_on_line._proof_1_2` | 2 | `New.zeta_zeros_on_line` | 2 |
| `New.zeta_zeros_on_line._proof_1_3` | 1 | `New.zeta_zeros_on_line` | 2 |
| `New.zeta_zeros_on_line._proof_1_4` | 1 | `New.zeta_zeros_on_line` | 2 |

A "region" and a "hangs from" in this file are statements about the graph: they say what lies below what, not that one declaration mentions another.
