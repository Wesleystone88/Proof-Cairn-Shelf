# Below `rhOfAll` in the spine of `riemannHypothesis`

**A region is structure, not a mathematical argument.** It says which declarations every route from the top to another declaration passes through. A large region is not by itself an important idea, and nothing here checks the mathematics.

2026-12-01. The spine was run again to save its tree; its report is **identical** to the published
[spine-rh.md](spine-rh.md) and `spine-rh.json` apart from the time taken. Brute force (deleting a declaration
and walking again) has only ever been run on the three largest regions of the whole tree, `rhOfAll`, `allChi`
and `everyCharacter` ([spine-rh-record.md](spine-rh-record.md)). **No other region on this page was checked
that way.** The tree is `D:/rh-spine/spine-rh-tree.md` (127,784,123 bytes), on one machine only.

A declaration's region is itself and everything only it leads to. "Whole" is the 1,468,389 declarations reached, not counting the top. "Folds into" is the parent a helper name belongs to under `tools/path_find_readable.py`'s rule.

Read from the saved tree (sha256 `d5c16f124e111cee862abe04b7c63e55e1c20b7e93c66821319b6a0c37bf80ac`) by `tools/spine_below.py`. Every region in it equals 1 plus its children's regions.

`rhOfAll` holds 1,417,175 declarations, 96.51% of the whole.

## Its own children in the spine

1,161 children; with `rhOfAll` itself their regions make up its 1,417,175.

The 50 largest are listed. The other 1,111 hold 1,562 declarations together, and the largest of them holds 6. Of all the children, 861 have only themselves.

| Region | Of the whole | Of `rhOfAll` | Name | Folds into |
|---|---|---|---|---|
| 1,414,945 | 96.36% | 99.84% | `allChi` | (itself) |
| 36 | under 0.01% | under 0.01% | `Complex.Gamma_mul_Gamma_add_half` | (itself) |
| 35 | under 0.01% | under 0.01% | `HurwitzZeta.hurwitzOddFEPair` | (itself) |
| 32 | under 0.01% | under 0.01% | `Complex.Gamma_mul_Gamma_one_sub` | (itself) |
| 27 | under 0.01% | under 0.01% | `ContinuousLinearMap.ring` | (itself) |
| 27 | under 0.01% | under 0.01% | `not_integrableOn_of_tendsto_norm_atTop_of_deriv_isBigO_filter` | (itself) |
| 26 | under 0.01% | under 0.01% | `ZMod.commRing` | (itself) |
| 22 | under 0.01% | under 0.01% | `Cardinal.mk_real` | (itself) |
| 22 | under 0.01% | under 0.01% | `Complex.norm_log_sub_logTaylor_le` | (itself) |
| 22 | under 0.01% | under 0.01% | `Complex.tendsto_euler_sin_prod` | (itself) |
| 20 | under 0.01% | under 0.01% | `Real.tendsto_one_add_div_pow_exp` | (itself) |
| 18 | under 0.01% | under 0.01% | `ContinuousLinearMap.toSeminormedRing` | (itself) |
| 18 | under 0.01% | under 0.01% | `FDerivMeasurableAux.differentiable_set_eq_D` | (itself) |
| 16 | under 0.01% | under 0.01% | `Fin.instCommRing` | (itself) |
| 16 | under 0.01% | under 0.01% | `RCLike.geometric_hahn_banach_compact_closed` | (itself) |
| 15 | under 0.01% | under 0.01% | `Complex.expOpenPartialHomeomorph` | (itself) |
| 15 | under 0.01% | under 0.01% | `Int.instLocallyFiniteOrder` | (itself) |
| 15 | under 0.01% | under 0.01% | `uniqueDiffWithinAt_iff_accPt` | (itself) |
| 14 | under 0.01% | under 0.01% | `UniformSpace.Completion.isUniformEmbedding_coe` | (itself) |
| 14 | under 0.01% | under 0.01% | `range_circleMap` | (itself) |
| 13 | under 0.01% | under 0.01% | `ContinuousLinearMap.mulLeftRight` | (itself) |
| 12 | under 0.01% | under 0.01% | `FormalMultilinearSeries.instAddCommGroup` | (itself) |
| 12 | under 0.01% | under 0.01% | `NormedRing.inverse_add_norm_diff_nth_order` | (itself) |
| 12 | under 0.01% | under 0.01% | `mellin_convergent_of_isBigO_scalar` | (itself) |
| 11 | under 0.01% | under 0.01% | `hasFPowerSeriesAt_iff` | (itself) |
| 10 | under 0.01% | under 0.01% | `HasFPowerSeriesAt.iterate_dslope_fslope_ne_zero` | (itself) |
| 9 | under 0.01% | under 0.01% | `Asymptotics.isLittleO_one_left_iff` | (itself) |
| 9 | under 0.01% | under 0.01% | `Complex.GammaIntegral_add_one` | (itself) |
| 9 | under 0.01% | under 0.01% | `MeasureTheory.integral_mono_measure` | (itself) |
| 9 | under 0.01% | under 0.01% | `Module.Dual.extendRCLike` | (itself) |
| 9 | under 0.01% | under 0.01% | `circleIntegral.integral_sub_zpow_of_ne` | (itself) |
| 9 | under 0.01% | under 0.01% | `instAddCommMonoidFormalMultilinearSeries` | (itself) |
| 9 | under 0.01% | under 0.01% | `tangentConeAt_closure` | (itself) |
| 8 | under 0.01% | under 0.01% | `Complex.Gammaℝ_div_Gammaℝ_one_sub` | (itself) |
| 8 | under 0.01% | under 0.01% | `Complex.arg_exp` | (itself) |
| 8 | under 0.01% | under 0.01% | `Complex.differentiableAt_Gamma` | (itself) |
| 8 | under 0.01% | under 0.01% | `ContinuousLinearMap.monoidWithZero` | (itself) |
| 8 | under 0.01% | under 0.01% | `ContinuousMultilinearMap.norm_mkPiAlgebra` | (itself) |
| 8 | under 0.01% | under 0.01% | `WeakFEPair.functional_equation` | (itself) |
| 8 | under 0.01% | under 0.01% | `measurable_fderiv` | (itself) |
| 7 | under 0.01% | under 0.01% | `Cardinal.mk_Ioo_real` | (itself) |
| 7 | under 0.01% | under 0.01% | `ContinuousLinearMap.semiring` | (itself) |
| 7 | under 0.01% | under 0.01% | `Formalism.VW.rh_of_every` | (itself) |
| 7 | under 0.01% | under 0.01% | `HurwitzZeta.hasSum_int_sinKernel` | (itself) |
| 7 | under 0.01% | under 0.01% | `hasDerivAt_jacobiTheta₂_fst` | (itself) |
| 7 | under 0.01% | under 0.01% | `instIsCodirectedOrder` | (itself) |
| 7 | under 0.01% | under 0.01% | `tendsto_setIntegral_peak_smul_of_integrableOn_of_tendsto` | (itself) |
| 7 | under 0.01% | under 0.01% | `tendsto_setIntegral_pow_smul_of_unique_maximum_of_isCompact_of_integrableOn` | (itself) |
| 6 | under 0.01% | under 0.01% | `AddMonoidHom.liftOfRightInverse` | (itself) |
| 6 | under 0.01% | under 0.01% | `Cardinal.mk_union_add_mk_inter` | (itself) |

## The trunk

From `rhOfAll`, follow the child with the largest region while it holds at least half of its parent's region.

| Step | Region | Of its parent | Of the whole | Name | Folds into |
|---|---|---|---|---|---|
| 0 | 1,417,175 | 96.51% | 96.51% | `rhOfAll` | (itself) |
| 1 | 1,414,945 | 99.84% | 96.36% | `allChi` | (itself) |
| 2 | 1,414,944 | 100.00% | 96.36% | `UpperTheory.FinalTheorems.everyCharacter` | (itself) |
| 3 | 983,217 | 69.49% | 66.96% | `UpperTheory.FinalTheorems.everyCharacter_of_row` | (itself) |
| 4 | 849,480 | 86.40% | 57.85% | `UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin` | (itself) |
| 5 | 543,325 | 63.96% | 37.00% | `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` | (itself) |
| 6 | 451,610 | 83.12% | 30.76% | `UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound` | (itself) |

It stops there: the largest of the 48,093 children of `UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound` is `GlobalTheory.Fc.S0.StageU.hypotheses_nonempty_of_unramified_exponents_alt`, with a region of 153,377, 33.96% of its parent.

## Three levels below, every region of at least 1% of the whole

Level 1 is the children of `rhOfAll`. Regions on one level do not overlap; a region contains the ones below it.

| Level | Region | Of the whole | Name | Hangs from | Folds into |
|---|---|---|---|---|---|
| 1 | 1,414,945 | 96.36% | `allChi` | `rhOfAll` | (itself) |
| 2 | 1,414,944 | 96.36% | `UpperTheory.FinalTheorems.everyCharacter` | `allChi` | (itself) |
| 3 | 983,217 | 66.96% | `UpperTheory.FinalTheorems.everyCharacter_of_row` | `UpperTheory.FinalTheorems.everyCharacter` | (itself) |
| 3 | 95,102 | 6.48% | `UpperTheory.Gal.Int.galoisLocalGlobalStrong_recParameter` | `UpperTheory.FinalTheorems.everyCharacter` | (itself) |

Every one of the 1,161 children, with its region, is in [spine-rh-below-children.tsv](spine-rh-below-children.tsv).
