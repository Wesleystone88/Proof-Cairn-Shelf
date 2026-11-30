# Routes to `riemannHypothesis`, before and after folding

Made by `tools/readable_examples.py` with `tools/path_find_readable.py` (its docstring has the rules for `via statement`, `via proof` and folding). Index `5a4ed377f5628622...`.

Read downwards: each name is used by the next. A route is the finder's one **shortest** route; others may exist. `via proof` means the name is only in the next one's body (for a definition that is its value, not a proof).

## How often folding matters

| Over every constant the top needs | |
|---|---|
| Constants | 1,484,704 |
| Names left after folding | 1,011,448 |
| Constants that fold into a parent | 473,256 |
| Routes that folding changes | 539,560 |
| Routes with a helper somewhere after the first name | 118,186 |
| Folded routes that visit one name twice | 151 |

So folding matters mostly because the piece asked about is itself a helper. **151 folded routes
come back to a name they already passed**: a parent reached once directly and again through one
of its helpers. Those are not shortened further; read them with that in mind.

Folding is by name only. It assumes a name like `foo._proof_1` belongs to `foo`, which is how
Lean names them, and does not check it.

## Ten routes that folding changes

**Chosen for having something to fold**, so they are not typical: seven with a helper in the middle and three starting at one (the rule is in the script's docstring).

| Piece | Hops before | Steps after folding | Hops via statement (before) | Via proof (before) |
|---|---|---|---|---|
| `AddCommGroup.toAddCommMonoid` | 5 | 4 | 1 | 4 |
| `AEMeasurable` | 10 | 9 | 1 | 9 |
| `Acc.of_fibration` | 15 | 14 | 0 | 15 |
| `Absorbs.eventually_nhdsNE_zero` | 20 | 18 | 0 | 20 |
| `AddCommGroup.tfae_modEq` | 25 | 23 | 1 | 24 |
| `AAInvW.EabHSmooth` | 30 | 29 | 1 | 29 |
| `Antitone.iInf_nat_add` | 35 | 34 | 0 | 35 |
| `AddAction.orbitRel._proof_2` | 8 | 6 | 1 | 7 |
| `Abelianization.lift._proof_3` | 16 | 14 | 1 | 15 |
| `AAInvW.not_inj._simp_1_1` | 24 | 23 | 0 | 24 |

### 1. `AddCommGroup.toAddCommMonoid`

**Before** (5 hops)

```text
AddCommGroup.toAddCommMonoid
  -> QuotientAddGroup.Quotient.addCommGroup._proof_1   [via proof]
  -> QuotientAddGroup.Quotient.addCommGroup   [via proof]
  -> riemannZeta   [via proof]
  -> RiemannHypothesis   [via proof]
  -> riemannHypothesis   [via statement]
```

**After folding** (4 steps)

```text
AddCommGroup.toAddCommMonoid
  -> QuotientAddGroup.Quotient.addCommGroup   [via proof]
  -> riemannZeta   [via proof]
  -> RiemannHypothesis   [via proof]
  -> riemannHypothesis   [via statement]
```

### 2. `AEMeasurable`

**Before** (10 hops)

```text
AEMeasurable
  -> ContinuousOn.aestronglyMeasurable   [via proof]
  -> ContinuousOn.integrableAt_nhdsWithin   [via proof]
  -> ContinuousOn.locallyIntegrableOn   [via proof]
  -> HurwitzZeta.hurwitzEvenFEPair._proof_3   [via proof]
  -> HurwitzZeta.hurwitzEvenFEPair   [via proof]
  -> HurwitzZeta.completedHurwitzZetaEven   [via proof]
  -> HurwitzZeta.hurwitzZetaEven   [via proof]
  -> riemannZeta   [via proof]
  -> RiemannHypothesis   [via proof]
  -> riemannHypothesis   [via statement]
```

**After folding** (9 steps)

```text
AEMeasurable
  -> ContinuousOn.aestronglyMeasurable   [via proof]
  -> ContinuousOn.integrableAt_nhdsWithin   [via proof]
  -> ContinuousOn.locallyIntegrableOn   [via proof]
  -> HurwitzZeta.hurwitzEvenFEPair   [via proof]
  -> HurwitzZeta.completedHurwitzZetaEven   [via proof]
  -> HurwitzZeta.hurwitzZetaEven   [via proof]
  -> riemannZeta   [via proof]
  -> RiemannHypothesis   [via proof]
  -> riemannHypothesis   [via statement]
```

### 3. `Acc.of_fibration`

**Before** (15 hops)

```text
Acc.of_fibration
  -> Acc.of_downward_closed   [via proof]
  -> Set.wellFoundedOn_range   [via proof]
  -> Valuation.Integers.wellFounded_gt_on_v_iff_discrete_mrange   [via proof]
  -> Valuation.Integers.isPrincipalIdealRing_iff_not_denselyOrdered   [via proof]
  -> instIsPrincipalIdealRingSubtypeAdicCompletionMemValuationSubringAdicCompletionIntegers   [via proof]
  -> instIsDiscreteValuationRingSubtypeAdicCompletionMemValuationSubringAdicCompletionIntegers   [via proof]
  -> GlobalTheory.AdelicUnitaryTop.properSpace_adicCompletion._proof_1_1   [via proof]
  -> GlobalTheory.AdelicUnitaryTop.properSpace_adicCompletion   [via proof]
  -> GlobalTheory.LocalData.isLocalField   [via proof]
  -> UpperTheory.Zero.LLC.recTExists   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

**After folding** (14 steps)

```text
Acc.of_fibration
  -> Acc.of_downward_closed   [via proof]
  -> Set.wellFoundedOn_range   [via proof]
  -> Valuation.Integers.wellFounded_gt_on_v_iff_discrete_mrange   [via proof]
  -> Valuation.Integers.isPrincipalIdealRing_iff_not_denselyOrdered   [via proof]
  -> instIsPrincipalIdealRingSubtypeAdicCompletionMemValuationSubringAdicCompletionIntegers   [via proof]
  -> instIsDiscreteValuationRingSubtypeAdicCompletionMemValuationSubringAdicCompletionIntegers   [via proof]
  -> GlobalTheory.AdelicUnitaryTop.properSpace_adicCompletion   [via proof]
  -> GlobalTheory.LocalData.isLocalField   [via proof]
  -> UpperTheory.Zero.LLC.recTExists   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

### 4. `Absorbs.eventually_nhdsNE_zero`

**Before** (20 hops)

```text
Absorbs.eventually_nhdsNE_zero
  -> UniformConvergenceCLM.continuous_of_continuous_uncurry   [via proof]
  -> ContinuousLinearMap.continuous_of_continuous_uncurry   [via proof]
  -> ContinuousLinearMap.toSpanSingletonCLE._proof_4   [via proof]
  -> ContinuousLinearMap.toSpanSingletonCLE   [via proof]
  -> contDiffOn_succ_iff_derivWithin   [via proof]
  -> contDiffOn_succ_iff_deriv_of_isOpen   [via proof]
  -> _private.Mathlib.Analysis.Calculus.ContDiff.Deriv.0.contDiff_succ_iff_deriv._simp_1_2   [via proof]
  -> contDiff_succ_iff_deriv   [via proof]
  -> contDiff_infty_iff_deriv   [via proof]
  -> GroundTheory.Heights₂.Heights.RadialPrimitive.primitive_contDiff   [via proof]
  -> GroundTheory.Heights₂.Heights.RadialPrimitive.proof   [via proof]
  -> GlobalTheory.CompanionTheory.VarLelong.regMassNearSmall   [via proof]
  -> PositivityTheory.Tls2.Pl.poincareLelongInv   [via proof]
  -> UpperTheory.LiteratureTheorems.poincare_lelong_inv_of_literature   [via proof]
  -> UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

**After folding** (18 steps)

```text
Absorbs.eventually_nhdsNE_zero
  -> UniformConvergenceCLM.continuous_of_continuous_uncurry   [via proof]
  -> ContinuousLinearMap.continuous_of_continuous_uncurry   [via proof]
  -> ContinuousLinearMap.toSpanSingletonCLE   [via proof]
  -> contDiffOn_succ_iff_derivWithin   [via proof]
  -> contDiffOn_succ_iff_deriv_of_isOpen   [via proof]
  -> contDiff_succ_iff_deriv   [via proof]
  -> contDiff_infty_iff_deriv   [via proof]
  -> GroundTheory.Heights₂.Heights.RadialPrimitive.primitive_contDiff   [via proof]
  -> GroundTheory.Heights₂.Heights.RadialPrimitive.proof   [via proof]
  -> GlobalTheory.CompanionTheory.VarLelong.regMassNearSmall   [via proof]
  -> PositivityTheory.Tls2.Pl.poincareLelongInv   [via proof]
  -> UpperTheory.LiteratureTheorems.poincare_lelong_inv_of_literature   [via proof]
  -> UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

### 5. `AddCommGroup.tfae_modEq`

**Before** (25 hops)

```text
AddCommGroup.tfae_modEq
  -> AddCommGroup.modEq_iff_toIcoMod_ne_toIocMod   [via proof]
  -> AddCommGroup.not_modEq_iff_toIcoMod_eq_toIocMod   [via proof]
  -> AddCommGroup.not_modEq_iff_toIcoDiv_eq_toIocDiv   [via proof]
  -> eventuallyEq_toIocDiv_nhds   [via proof]
  -> continuousAt_toIocMod   [via proof]
  -> AddCircle.continuousAt_equivIoc   [via proof]
  -> AddCircle.measurableEquivIoc._proof_1   [via proof]
  -> AddCircle.measurableEquivIoc   [via proof]
  -> AddCircle.integral_preimage   [via proof]
  -> AddCircle.intervalIntegral_preimage   [via proof]
  -> fourierCoeff_eq_intervalIntegral   [via proof]
  -> Real.fourierCoeff_tsum_comp_add   [via proof]
  -> Real.tsum_eq_tsum_fourier   [via proof]
  -> Real.tsum_eq_tsum_fourier_of_rpow_decay_of_summable   [via proof]
  -> Real.tsum_eq_tsum_fourier_of_rpow_decay   [via proof]
  -> Complex.tsum_exp_neg_quadratic   [via proof]
  -> jacobiTheta₂_functional_equation   [via proof]
  -> HurwitzZeta.evenKernel_functional_equation   [via proof]
  -> HurwitzZeta.hurwitzEvenFEPair._proof_2   [via proof]
  -> HurwitzZeta.hurwitzEvenFEPair   [via proof]
  -> HurwitzZeta.completedHurwitzZetaEven   [via proof]
  -> HurwitzZeta.hurwitzZetaEven   [via proof]
  -> riemannZeta   [via proof]
  -> RiemannHypothesis   [via proof]
  -> riemannHypothesis   [via statement]
```

**After folding** (23 steps)

```text
AddCommGroup.tfae_modEq
  -> AddCommGroup.modEq_iff_toIcoMod_ne_toIocMod   [via proof]
  -> AddCommGroup.not_modEq_iff_toIcoMod_eq_toIocMod   [via proof]
  -> AddCommGroup.not_modEq_iff_toIcoDiv_eq_toIocDiv   [via proof]
  -> eventuallyEq_toIocDiv_nhds   [via proof]
  -> continuousAt_toIocMod   [via proof]
  -> AddCircle.continuousAt_equivIoc   [via proof]
  -> AddCircle.measurableEquivIoc   [via proof]
  -> AddCircle.integral_preimage   [via proof]
  -> AddCircle.intervalIntegral_preimage   [via proof]
  -> fourierCoeff_eq_intervalIntegral   [via proof]
  -> Real.fourierCoeff_tsum_comp_add   [via proof]
  -> Real.tsum_eq_tsum_fourier   [via proof]
  -> Real.tsum_eq_tsum_fourier_of_rpow_decay_of_summable   [via proof]
  -> Real.tsum_eq_tsum_fourier_of_rpow_decay   [via proof]
  -> Complex.tsum_exp_neg_quadratic   [via proof]
  -> jacobiTheta₂_functional_equation   [via proof]
  -> HurwitzZeta.evenKernel_functional_equation   [via proof]
  -> HurwitzZeta.hurwitzEvenFEPair   [via proof]
  -> HurwitzZeta.completedHurwitzZetaEven   [via proof]
  -> HurwitzZeta.hurwitzZetaEven   [via proof]
  -> riemannZeta   [via proof]
  -> RiemannHypothesis   [via proof]
  -> riemannHypothesis   [via statement]
```

### 6. `AAInvW.EabHSmooth`

**Before** (30 hops)

```text
AAInvW.EabHSmooth
  -> AAInvW.eab_h_smooth   [via statement]
  -> AAInvW.mE._proof_1   [via proof]
  -> AAInvW.mE   [via proof]
  -> AAInvW.operator_model   [via proof]
  -> operators_commute_translations   [via proof]
  -> Formalism.FourierDecayAlt.P.operators_commute_translations'   [via proof]
  -> Formalism.FourierDecayAlt.P.VandermondePolynomialIntegral.pt_poly   [via proof]
  -> Formalism.FourierDecayAlt.P.VandermondePolynomialIntegral.polyTop_of   [via proof]
  -> Formalism.FourierDecayAlt.P.polynomial_top   [via proof]
  -> Formalism.FourierDecayAlt.P.degree_top   [via proof]
  -> Formalism.FourierDecayAlt.P.built_bounds_compact_of_head_top   [via proof]
  -> Formalism.FourierDecayAlt.P.pb_builtBounds2Cpt_of_mkTop   [via proof]
  -> Formalism.FourierDecayAlt.P.built_bounds_compact   [via proof]
  -> Formalism.FourierDecayAlt.Final.pb_builtBounds2Cpt   [via proof]
  -> GlobalTheory.carrierNeedsFromD   [via proof]
  -> GlobalTheory.CarrierGap.carrierP   [via proof]
  -> GlobalTheory.CarrierGap.offDiag   [via proof]
  -> GlobalTheory.LocalRows.at_choice_alt   [via proof]
  -> GlobalTheory.LocalRows.sLp_sO_hTF_of_siegelWeil   [via proof]
  -> GlobalTheory.LocalRows.lg1_sLp_sO_hTF   [via proof]
  -> GlobalTheory.Fc.AllAtMemberStage0.allRows_of_open0_alt   [via proof]
  -> GlobalTheory.Fc.S0.StageU.hypotheses_nonempty_of_unramified_exponents_alt   [via proof]
  -> UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound   [via proof]
  -> UpperTheory.Lit.every_character_of_theta_integrals_local_matching   [via proof]
  -> UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

**After folding** (29 steps)

```text
AAInvW.EabHSmooth
  -> AAInvW.eab_h_smooth   [via statement]
  -> AAInvW.mE   [via proof]
  -> AAInvW.operator_model   [via proof]
  -> operators_commute_translations   [via proof]
  -> Formalism.FourierDecayAlt.P.operators_commute_translations'   [via proof]
  -> Formalism.FourierDecayAlt.P.VandermondePolynomialIntegral.pt_poly   [via proof]
  -> Formalism.FourierDecayAlt.P.VandermondePolynomialIntegral.polyTop_of   [via proof]
  -> Formalism.FourierDecayAlt.P.polynomial_top   [via proof]
  -> Formalism.FourierDecayAlt.P.degree_top   [via proof]
  -> Formalism.FourierDecayAlt.P.built_bounds_compact_of_head_top   [via proof]
  -> Formalism.FourierDecayAlt.P.pb_builtBounds2Cpt_of_mkTop   [via proof]
  -> Formalism.FourierDecayAlt.P.built_bounds_compact   [via proof]
  -> Formalism.FourierDecayAlt.Final.pb_builtBounds2Cpt   [via proof]
  -> GlobalTheory.carrierNeedsFromD   [via proof]
  -> GlobalTheory.CarrierGap.carrierP   [via proof]
  -> GlobalTheory.CarrierGap.offDiag   [via proof]
  -> GlobalTheory.LocalRows.at_choice_alt   [via proof]
  -> GlobalTheory.LocalRows.sLp_sO_hTF_of_siegelWeil   [via proof]
  -> GlobalTheory.LocalRows.lg1_sLp_sO_hTF   [via proof]
  -> GlobalTheory.Fc.AllAtMemberStage0.allRows_of_open0_alt   [via proof]
  -> GlobalTheory.Fc.S0.StageU.hypotheses_nonempty_of_unramified_exponents_alt   [via proof]
  -> UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound   [via proof]
  -> UpperTheory.Lit.every_character_of_theta_integrals_local_matching   [via proof]
  -> UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

### 7. `Antitone.iInf_nat_add`

**Before** (35 hops)

```text
Antitone.iInf_nat_add
  -> Antitone.iInter_nat_add   [via proof]
  -> cantorSet_eq_union_halves   [via proof]
  -> cantorStep_mem_cantorSet   [via proof]
  -> cantorSequence_mem_cantorSet   [via proof]
  -> le_ofDigits_cantorToTernary_sum   [via proof]
  -> ofDigits_cantorToTernary   [via proof]
  -> cantorSetEquivNatToBool._proof_5   [via proof]
  -> cantorSetEquivNatToBool   [via proof]
  -> cantorSetHomeomorphNatToBool   [via proof]
  -> GlobalTheory.OrbitSection.exists_section_compact   [via proof]
  -> GlobalTheory.OrbitSection.measurableSet_orbit_and_exists_section   [via proof]
  -> GlobalTheory.GaugeSquare.square   [via proof]
  -> GlobalTheory.T.unitaryStabilizer_measure_independent_of_path   [via proof]
  -> GlobalTheory.GaugeEx.exists_std_family   [via proof]
  -> GlobalTheory.GaugeEx.exists_isGauge_of_isCMExt   [via proof]
  -> GlobalTheory.GaugeEx.exists_isGauge   [via proof]
  -> GlobalTheory.Mem.Top.Bl.CoreAsm.stepW_core   [via proof]
  -> GlobalTheory.T.exists_constructedCore_of_all_construction_stages   [via proof]
  -> GlobalTheory.Mem.Top.Bl.memberE_of_steps2   [via proof]
  -> GlobalTheory.T.exists_member_of_construction_steps_secondPass   [via proof]
  -> GlobalTheory.Mem.Top.Closing.memberE_closing_alt_alt   [via proof]
  -> GlobalTheory.Mem.Top.Bl.exists_baseLattice_of_pair_alt   [via proof]
  -> GlobalTheory.Mem.Top.Bl.exists_baseLattice_of_prime_alt   [via proof]
  -> GlobalTheory.T.member_exists_baseLattice_alt   [via proof]
  -> GlobalTheory.Fc.StageOneU.member_bundles_large_unramified_exponents_alt   [via proof]
  -> GlobalTheory.T.large_unramified_exponent_bundles_exist_alt   [via proof]
  -> GlobalTheory.Fc.S0.StageU.hypotheses_nonempty_of_unramified_exponents_alt   [via proof]
  -> UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound   [via proof]
  -> UpperTheory.Lit.every_character_of_theta_integrals_local_matching   [via proof]
  -> UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

**After folding** (34 steps)

```text
Antitone.iInf_nat_add
  -> Antitone.iInter_nat_add   [via proof]
  -> cantorSet_eq_union_halves   [via proof]
  -> cantorStep_mem_cantorSet   [via proof]
  -> cantorSequence_mem_cantorSet   [via proof]
  -> le_ofDigits_cantorToTernary_sum   [via proof]
  -> ofDigits_cantorToTernary   [via proof]
  -> cantorSetEquivNatToBool   [via proof]
  -> cantorSetHomeomorphNatToBool   [via proof]
  -> GlobalTheory.OrbitSection.exists_section_compact   [via proof]
  -> GlobalTheory.OrbitSection.measurableSet_orbit_and_exists_section   [via proof]
  -> GlobalTheory.GaugeSquare.square   [via proof]
  -> GlobalTheory.T.unitaryStabilizer_measure_independent_of_path   [via proof]
  -> GlobalTheory.GaugeEx.exists_std_family   [via proof]
  -> GlobalTheory.GaugeEx.exists_isGauge_of_isCMExt   [via proof]
  -> GlobalTheory.GaugeEx.exists_isGauge   [via proof]
  -> GlobalTheory.Mem.Top.Bl.CoreAsm.stepW_core   [via proof]
  -> GlobalTheory.T.exists_constructedCore_of_all_construction_stages   [via proof]
  -> GlobalTheory.Mem.Top.Bl.memberE_of_steps2   [via proof]
  -> GlobalTheory.T.exists_member_of_construction_steps_secondPass   [via proof]
  -> GlobalTheory.Mem.Top.Closing.memberE_closing_alt_alt   [via proof]
  -> GlobalTheory.Mem.Top.Bl.exists_baseLattice_of_pair_alt   [via proof]
  -> GlobalTheory.Mem.Top.Bl.exists_baseLattice_of_prime_alt   [via proof]
  -> GlobalTheory.T.member_exists_baseLattice_alt   [via proof]
  -> GlobalTheory.Fc.StageOneU.member_bundles_large_unramified_exponents_alt   [via proof]
  -> GlobalTheory.T.large_unramified_exponent_bundles_exist_alt   [via proof]
  -> GlobalTheory.Fc.S0.StageU.hypotheses_nonempty_of_unramified_exponents_alt   [via proof]
  -> UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound   [via proof]
  -> UpperTheory.Lit.every_character_of_theta_integrals_local_matching   [via proof]
  -> UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

### 8. `AddAction.orbitRel._proof_2`

**Before** (8 hops)

```text
AddAction.orbitRel._proof_2
  -> AddAction.orbitRel._proof_3   [via proof]
  -> AddAction.orbitRel   [via proof]
  -> QuotientAddGroup.leftRel   [via proof]
  -> QuotientAddGroup.instDecidableEqQuotientAddSubgroupOfDecidablePredMem   [via proof]
  -> HurwitzZeta.hurwitzZetaEven   [via proof]
  -> riemannZeta   [via proof]
  -> RiemannHypothesis   [via proof]
  -> riemannHypothesis   [via statement]
```

**After folding** (6 steps)

```text
AddAction.orbitRel
  -> QuotientAddGroup.leftRel   [via proof]
  -> QuotientAddGroup.instDecidableEqQuotientAddSubgroupOfDecidablePredMem   [via proof]
  -> HurwitzZeta.hurwitzZetaEven   [via proof]
  -> riemannZeta   [via proof]
  -> RiemannHypothesis   [via proof]
  -> riemannHypothesis   [via statement]
```

### 9. `Abelianization.lift._proof_3`

**Before** (16 hops)

```text
Abelianization.lift._proof_3
  -> Abelianization.lift._proof_4   [via statement]
  -> Abelianization.lift   [via proof]
  -> FreeAbelianGroup.lift   [via proof]
  -> FreeAbelianGroup.toFinsupp   [via proof]
  -> FreeAbelianGroup.equivFinsupp   [via proof]
  -> AffineAddMonoid.embedding   [via proof]
  -> AffineAddMonoid.to_twoUniqueSums   [via proof]
  -> ChowFormCompatibility.chow_form_unique_up_to_constant   [via proof]
  -> ChowFormCompatibility.chow_form_hyperplane_section   [via proof]
  -> SelfIntersectionVolumeEstimates.topCovolSlim2_use_alt_alt   [via proof]
  -> UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

**After folding** (14 steps)

```text
Abelianization.lift
  -> FreeAbelianGroup.lift   [via proof]
  -> FreeAbelianGroup.toFinsupp   [via proof]
  -> FreeAbelianGroup.equivFinsupp   [via proof]
  -> AffineAddMonoid.embedding   [via proof]
  -> AffineAddMonoid.to_twoUniqueSums   [via proof]
  -> ChowFormCompatibility.chow_form_unique_up_to_constant   [via proof]
  -> ChowFormCompatibility.chow_form_hyperplane_section   [via proof]
  -> SelfIntersectionVolumeEstimates.topCovolSlim2_use_alt_alt   [via proof]
  -> UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

### 10. `AAInvW.not_inj._simp_1_1`

**Before** (24 hops)

```text
AAInvW.not_inj._simp_1_1
  -> AAInvW.not_inj   [via proof]
  -> Formalism.FourierDecayAlt.P.CutMP.RInvCB.det_Mr_sum   [via proof]
  -> Formalism.FourierDecayAlt.P.CutMP.inverse_beta_positive_holds   [via proof]
  -> Formalism.FourierDecayAlt.P.CutMP.inverse_function_positive_holds   [via proof]
  -> Formalism.FourierDecayAlt.P.CutSE.rDSOpRGrp_of_nice   [via proof]
  -> Formalism.FourierDecayAlt.P.CutSE.spectral_right_group_action   [via proof]
  -> Formalism.FourierDecayAlt.P.CutSE.spectral_operator_R   [via proof]
  -> Formalism.FourierDecayAlt.P.CutSE.actual_compact_theorem   [via proof]
  -> GlobalTheory.carrierNeedsFromD   [via proof]
  -> GlobalTheory.CarrierGap.carrierP   [via proof]
  -> GlobalTheory.CarrierGap.offDiag   [via proof]
  -> GlobalTheory.LocalRows.at_choice_alt   [via proof]
  -> GlobalTheory.LocalRows.sLp_sO_hTF_of_siegelWeil   [via proof]
  -> GlobalTheory.LocalRows.lg1_sLp_sO_hTF   [via proof]
  -> GlobalTheory.Fc.AllAtMemberStage0.allRows_of_open0_alt   [via proof]
  -> GlobalTheory.Fc.S0.StageU.hypotheses_nonempty_of_unramified_exponents_alt   [via proof]
  -> UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound   [via proof]
  -> UpperTheory.Lit.every_character_of_theta_integrals_local_matching   [via proof]
  -> UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

**After folding** (23 steps)

```text
AAInvW.not_inj
  -> Formalism.FourierDecayAlt.P.CutMP.RInvCB.det_Mr_sum   [via proof]
  -> Formalism.FourierDecayAlt.P.CutMP.inverse_beta_positive_holds   [via proof]
  -> Formalism.FourierDecayAlt.P.CutMP.inverse_function_positive_holds   [via proof]
  -> Formalism.FourierDecayAlt.P.CutSE.rDSOpRGrp_of_nice   [via proof]
  -> Formalism.FourierDecayAlt.P.CutSE.spectral_right_group_action   [via proof]
  -> Formalism.FourierDecayAlt.P.CutSE.spectral_operator_R   [via proof]
  -> Formalism.FourierDecayAlt.P.CutSE.actual_compact_theorem   [via proof]
  -> GlobalTheory.carrierNeedsFromD   [via proof]
  -> GlobalTheory.CarrierGap.carrierP   [via proof]
  -> GlobalTheory.CarrierGap.offDiag   [via proof]
  -> GlobalTheory.LocalRows.at_choice_alt   [via proof]
  -> GlobalTheory.LocalRows.sLp_sO_hTF_of_siegelWeil   [via proof]
  -> GlobalTheory.LocalRows.lg1_sLp_sO_hTF   [via proof]
  -> GlobalTheory.Fc.AllAtMemberStage0.allRows_of_open0_alt   [via proof]
  -> GlobalTheory.Fc.S0.StageU.hypotheses_nonempty_of_unramified_exponents_alt   [via proof]
  -> UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound   [via proof]
  -> UpperTheory.Lit.every_character_of_theta_integrals_local_matching   [via proof]
  -> UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

## The ten fixed in advance

Picked before any route was looked at: the three axioms, `riemannZeta`, `DirichletCharacter.LFunction`, `Nat`, and the first plain name at 8, 16, 24 and 32 hops. **None of these routes has a helper in it**, so folding changes none of them.

| Piece | Hops before | Steps after folding | Hops via statement (before) | Via proof (before) |
|---|---|---|---|---|
| `propext` | 4 | 4 | 0 | 4 |
| `Classical.choice` | 6 | 6 | 0 | 6 |
| `Quot.sound` | 5 | 5 | 0 | 5 |
| `riemannZeta` | 2 | 2 | 1 | 1 |
| `DirichletCharacter.LFunction` | 3 | 3 | 0 | 3 |
| `Nat` | 2 | 2 | 1 | 1 |
| `AbsoluteValue.Completion` | 8 | 8 | 3 | 5 |
| `AAInvW.EabHLocal` | 16 | 16 | 1 | 15 |
| `AAInvW.LeftAA` | 24 | 24 | 1 | 23 |
| `AddCommGrpCat.enoughInjectives` | 32 | 32 | 0 | 32 |

### 1. `propext`

**Before** (4 hops)

```text
propext
  -> Formalism.VW.rh_of_right   [via proof]
  -> Formalism.VW.rh_of_every   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

**After:** nothing to fold.

### 2. `Classical.choice`

**Before** (6 hops)

```text
Classical.choice
  -> Classical.propDecidable   [via proof]
  -> Real.linearOrder   [via proof]
  -> Formalism.VW.rh_of_right   [via proof]
  -> Formalism.VW.rh_of_every   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

**After:** nothing to fold.

### 3. `Quot.sound`

**Before** (5 hops)

```text
Quot.sound
  -> funext   [via proof]
  -> DirichletCharacter.LFunction_modOne_eq   [via proof]
  -> Formalism.VW.rh_of_every   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

**After:** nothing to fold.

### 4. `riemannZeta`

**Before** (2 hops)

```text
riemannZeta
  -> RiemannHypothesis   [via proof]
  -> riemannHypothesis   [via statement]
```

**After:** nothing to fold.

### 5. `DirichletCharacter.LFunction`

**Before** (3 hops)

```text
DirichletCharacter.LFunction
  -> Formalism.VW.rh_of_every   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

**After:** nothing to fold.

### 6. `Nat`

**Before** (2 hops)

```text
Nat
  -> RiemannHypothesis   [via proof]
  -> riemannHypothesis   [via statement]
```

**After:** nothing to fold.

### 7. `AbsoluteValue.Completion`

**Before** (8 hops)

```text
AbsoluteValue.Completion
  -> NumberField.InfinitePlace.Completion   [via statement]
  -> GlobalTheory.ContraPair.PolarizedPair   [via statement]
  -> UpperTheory.GalStar.Row0b   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via statement]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

**After:** nothing to fold.

### 8. `AAInvW.EabHLocal`

**Before** (16 hops)

```text
AAInvW.EabHLocal
  -> AAInvW.eab_h_local   [via statement]
  -> GlobalTheory.CompanionTheory.ActEquivK.eab_local   [via proof]
  -> GlobalTheory.CompanionTheory.ActEquivK.eword_mul_right   [via proof]
  -> GlobalTheory.CompanionTheory.ActEquivK.actEquiv   [via proof]
  -> GlobalTheory.T.action_equivariance_statement   [via proof]
  -> PositivityTheory.RgDs.K.key_identity_holds   [via proof]
  -> PositivityTheory.RgFd.B.fdAll   [via proof]
  -> PositivityTheory.RgFd.B.formalDegreeCompactDual   [via proof]
  -> UpperTheory.LiteratureTheorems.formal_degree_compact_dual_of_literature   [via proof]
  -> UpperTheory.LiteratureTheorems.published_results_eigen   [via proof]
  -> UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

**After:** nothing to fold.

### 9. `AAInvW.LeftAA`

**Before** (24 hops)

```text
AAInvW.LeftAA
  -> AAInvW.left_aa   [via statement]
  -> Formalism.FourierDecayAlt.P.CutMP.CapInv.rho_AA_ck   [via proof]
  -> Formalism.FourierDecayAlt.P.CutMP.rdsag_capInv   [via proof]
  -> Formalism.FourierDecayAlt.P.CutSE.spectral_group_action   [via proof]
  -> Formalism.FourierDecayAlt.P.CutSE.spectral_operator_A_adjoint   [via proof]
  -> Formalism.FourierDecayAlt.P.CutSE.rDIdentSpec_of_R   [via proof]
  -> Formalism.FourierDecayAlt.P.CutSE.thmPActualCpt_of_R   [via proof]
  -> Formalism.FourierDecayAlt.P.CutSE.actual_compact_theorem   [via proof]
  -> GlobalTheory.carrierNeedsFromD   [via proof]
  -> GlobalTheory.CarrierGap.carrierP   [via proof]
  -> GlobalTheory.CarrierGap.offDiag   [via proof]
  -> GlobalTheory.LocalRows.at_choice_alt   [via proof]
  -> GlobalTheory.LocalRows.sLp_sO_hTF_of_siegelWeil   [via proof]
  -> GlobalTheory.LocalRows.lg1_sLp_sO_hTF   [via proof]
  -> GlobalTheory.Fc.AllAtMemberStage0.allRows_of_open0_alt   [via proof]
  -> GlobalTheory.Fc.S0.StageU.hypotheses_nonempty_of_unramified_exponents_alt   [via proof]
  -> UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound   [via proof]
  -> UpperTheory.Lit.every_character_of_theta_integrals_local_matching   [via proof]
  -> UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

**After:** nothing to fold.

### 10. `AddCommGrpCat.enoughInjectives`

**Before** (32 hops)

```text
AddCommGrpCat.enoughInjectives
  -> instEnoughInjectivesModuleCatInt   [via proof]
  -> ModuleCat.enoughInjectives   [via proof]
  -> instEnoughInjectivesModuleCatOfSmall   [via proof]
  -> GlobalTheory.SelFun.exists_torsion_extension   [via proof]
  -> GlobalTheory.T.exists_torsion_module_extending_residue_maps   [via proof]
  -> GlobalTheory.KRep.few_relations   [via proof]
  -> GlobalTheory.KRep.kernelRep   [via proof]
  -> GlobalTheory.T.torsion_left_exact_functor_kernel_square_matrix   [via proof]
  -> GlobalTheory.SelFun.oneMatrix_of_galoisCohomology   [via proof]
  -> GlobalTheory.T.selmerPresentationMatrix_of_galois_cohomology   [via proof]
  -> GlobalTheory.TwExportTop.twistAllPowers_of_galoisCohomology_classField   [via proof]
  -> GlobalTheory.ExportClose.exportAt_of_bundles_alt   [via proof]
  -> GlobalTheory.T.realization_of_published_alt   [via proof]
  -> GlobalTheory.ExportClose0.exportAt_bundles_alt   [via proof]
  -> GlobalTheory.T.series_realization_of_published_alt   [via proof]
  -> GlobalTheory.ExportFirst.exportF_isBuiltE_alt_alt   [via proof]
  -> GlobalTheory.Mem.Top.ExportTrue.exportF_prmR_alt_alt   [via proof]
  -> GlobalTheory.T.automorphy_of_hypotheses_alt_alt   [via proof]
  -> GlobalTheory.Mem.Top.Bl.exists_baseLattice_of_pair_alt   [via proof]
  -> GlobalTheory.Mem.Top.Bl.exists_baseLattice_of_prime_alt   [via proof]
  -> GlobalTheory.T.member_exists_baseLattice_alt   [via proof]
  -> GlobalTheory.Fc.StageOneU.member_bundles_large_unramified_exponents_alt   [via proof]
  -> GlobalTheory.T.large_unramified_exponent_bundles_exist_alt   [via proof]
  -> GlobalTheory.Fc.S0.StageU.hypotheses_nonempty_of_unramified_exponents_alt   [via proof]
  -> UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound   [via proof]
  -> UpperTheory.Lit.every_character_of_theta_integrals_local_matching   [via proof]
  -> UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

**After:** nothing to fold.
