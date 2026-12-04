Descriptive. The operation labels and their readings are Askianakis's; this file only places his anchors on our map.

# Askianakis crosswalk

4 December 2026, Claude Code (JOB 132). Tool: `tools/askianakis_crosswalk.py`; full output, with the
operation names, in [askianakis-crosswalk.json](askianakis-crosswalk.json). Not pre-registered, not a test.

**The 58 rows of the paper's inventory are worked examples** (56 distinct ordered pairs of anchors), not a
map of the whole proof.

## Inputs

- Paper: arXiv 2612.00887v1, sha256 `e4b8f58c453f4ff3736dcf25a74c8bfdafb9ee722e80805fc60aaafe2f7c664a`. Its ancillary files were not fetched.
- Ledger: `leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis` at `5368c189c53ad0b3e8dde49133a58ae754a31fa1`,
  `data/operations.csv`, sha256 `61ef00a6506aeeec0ef1de74fde17ec967e956b4c242872e602c70d6abc835da`, 78 records.
- Source: our archive (sha256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`); the 87 files used were checked against
  the blob ids of commit `40e56bab` (see `source-check`).
- Index fingerprint `5a4ed377f562862271d3628ad5d7ac5f7b1e7c9e2d22821e25efca322f59fc54`; spine tree sha256 `d5c16f124e111cee862abe04b7c63e55e1c20b7e93c66821319b6a0c37bf80ac`.

## The paper's links against the ledger (a rerun of Dot's claim)

Appendix B, pages 19-21: 58 rows, 58 distinct IDs, the same IDs as the ledger's A and G rows. In **58 of 58** rows the paper's one Lean link equals
the ledger's `producer_source`. 0 Lean links on those pages fall in no row. The appendix links producers;
consumers are in the ledger only.

## Anchors

132 file-and-line anchors in the ledger's two columns; **132 resolved** to a declaration of the index, 0 not.
They name 114 distinct declarations: 109 in `riemannHypothesis`'s cone, 5 on the trunk.
24 further entries of those columns are not anchors into this commit.
For 132 of the 132 resolved anchors the anchor's own line holds the declaration's last name.

A region is itself and everything only it leads to; depth counts from `riemannHypothesis`; the trunk follows
the largest child while it holds at least half of its parent's region:

`riemannHypothesis` → `rhOfAll` → `allChi` → `UpperTheory.FinalTheorems.everyCharacter` → `UpperTheory.FinalTheorems.everyCharacter_of_row` → `UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin` → `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` → `UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound`.

### Anchors that did not resolve

- none

### Entries that are not anchors into commit 40e56bab

- `R06` producer: not a file-and-line anchor: `15286 15287 698202 698203`
- `R06` consumer: not a file-and-line anchor: `555072 555558`
- `R07` producer: not a file-and-line anchor: `475433 475689`
- `R07` consumer: not a file-and-line anchor: `511795 500574 499756 502100`
- `R08` producer: not a file-and-line anchor: `475612 475198`
- `R08` consumer: not a file-and-line anchor: `511432 511737 500574 502100`
- `C01` producer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean#L38-L99`
- `C01` consumer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L147-L167`
- `C02` producer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L215-L239`
- `C02` consumer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L92-L155`
- `C03` producer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L134-L178`
- `C03` consumer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L75-L92`
- `C04` producer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L118-L169`
- `C04` consumer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L78-L92`
- `C05` producer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/OneDeterminant.lean#L88-L111 | https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/FillingTheorem.lean#L16-L40`
- `C05` consumer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L78-L92`
- `C06` producer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L16-L71`
- `C06` consumer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L118-L146`
- `C07` producer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L60-L92`
- `C07` consumer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L118-L146`
- `C08` producer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L208-L249`
- `C08` consumer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L157`
- `C09` producer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/PrimeError.lean#L66-L111 | https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean#L147-L206`
- `C09` consumer: a link into another repository: `https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean#L24-L37`

## Producers

| ID | declaration | in cone | region | depth | immediate dominator | on trunk |
|---|---|---|---:|---:|---|---|
| A01 | `Deduction.zeroFree_of_rpow_window` | yes | 106 | 11 | `UpperTheory.Comparison₂.formB` | no |
| A02 | `Formalism.HC.level_of_tiedWin` | yes | 4 | 12 | `Formalism.HC.zeroFreeOn_of_tiedWin` | no |
| A03 | `Deduction.mellin_Gchi_of_ne_one_ramp` | yes | 9 | 16 | `Deduction.mellin_Gchi_of_ne_one` | no |
| A04 | `Deduction.mellin_Gchi_modOne` | yes | 9 | 15 | `Deduction.poleData_char` | no |
| A05 | `Deduction.logDeriv_local` | yes | 2 | 16 | `Deduction.poleData_abstract` | no |
| A06 | `Deduction.poleData` | yes | 55 | 13 | `Deduction.lemmaL` | no |
| A07 | `Formalism.HC.Level.ofSub` | yes | 1 | 9 | `UpperTheory.Top.zero_free_all_of_green_v_win` | no |
| A08 | `Deduction.windowHypU_of_windowHyp` | yes | 3 | 13 | `Deduction.lemmaL` | no |
| A09 | `Deduction.landau_window_key` | yes | 16 | 14 | `Deduction.landau_window` | no |
| A10 | `Deduction.landau_tails_chernoff` | yes | 3 | 16 | `Deduction.landau_tails` | no |
| A11 | `Deduction.landau_coeff` | yes | 6 | 15 | `Deduction.landau_window_key` | no |
| A12 | `Deduction.landau_nearest` | yes | 2 | 14 | `Deduction.landau_window` | no |
| A13 | `Deduction.landau_pole_asym` | yes | 2 | 14 | `Deduction.landau_window` | no |
| A14 | `Deduction.landau_dichotomy` | yes | 2 | 14 | `Deduction.landau_window` | no |
| A15 | `Deduction.landau_window` | yes | 37 | 13 | `Deduction.lemmaL` | no |
| A16 | `Deduction.charFamily_LFunction_ne_zero_of_one_le_re` | yes | 1 | 13 | `Deduction.lemmaL` | no |
| A17 | `Claim.factor_ne_zero` | no | | | | |
| A18 | `Claim.gamma_ne_zero` | no | | | | |
| A19 | `Claim.gamma_ne_zero` | no | | | | |
| A20 | `Formalism.VW.rh_of_every` | yes | 7 | 2 | `rhOfAll` | no |
| A21 | `allChi` | yes | 1,414,945 | 2 | `rhOfAll` | yes |
| G01 | `UpperTheory.Top.TwistForm` | yes | 1 | 12 | `UpperTheory.T3.supplyOfAdmOf` | no |
| G02 | `QH.pairEx` | yes | 1,276 | 12 | `UpperTheory.T3.supplyOfAdmOf` | no |
| G03 | `UpperTheory.T3.shortNorm` | yes | 510 | 7 | `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` | no |
| G04 | `UpperTheory.Gal.Desc.desc_of` | yes | 6 | 6 | `UpperTheory.Gal.Desc.desc` | no |
| G05 | `UpperTheory.GalStar.PropsB` | yes | 1 | 4 | `UpperTheory.FinalTheorems.everyCharacter` | no |
| G06 | `UpperTheory.Gal.Int.coreAll_of` | yes | 2,694 | 8 | `UpperTheory.Gal.Int.galoisLocalGlobal_of_geometry_lift` | no |
| G07 | `UpperTheory.One.vwin_of_row` | yes | 92,705 | 5 | `UpperTheory.FinalTheorems.everyCharacter_of_row` | no |
| G08 | `PositivityTheory.Lit1.PTN.nineAddFS_V` | yes | 133 | 6 | `PositivityTheory.Lit1.PTN.poitouTateNormalised_holds` | no |
| G09 | `UpperTheory.V.Published.FerreroWashington` | yes | 1 | 11 | `UpperTheory.V.HV.DescentVanishingReductions.vwin_of_hypotheses_H_E_alt` | no |
| G10 | `UpperTheory.V.HV.PlusLe` | yes | 2 | 16 | `UpperTheory.V.HV.pointHV_of_counts` | no |
| G11 | `UpperTheory.V.Win.exc` | yes | 9 | 14 | `UpperTheory.V.Win.thmBab_of` | no |
| G12 | `UpperTheory.V.Win.exc` | yes | 9 | 14 | `UpperTheory.V.Win.thmBab_of` | no |
| G13 | `UpperTheory.V.Z.J.propGK_of_numberU3U_of_oneCharU` | yes | 15 | 12 | `UpperTheory.V.Z.J.count_i_of_printed_bound_k_kato_automorphy` | no |
| G14 | `UpperTheory.V.HV.sumOut` | yes | 15 | 16 | `UpperTheory.V.HV.pointHV_of_counts` | no |
| G15 | `UpperTheory.Top.winPairs` | yes | 3 | 12 | `UpperTheory.T3.supplyOfAdmOf` | no |
| G16 | `Formalism.FrobeniusOrbits.ThickExists.noRel_image` | yes | 3 | 8 | `Formalism.FrobeniusOrbits.hostThickExists` | no |
| G17 | `UpperTheory.T3.supplyOfAdmOf` | yes | 1,706 | 11 | `UpperTheory.Top.supplyOfAdm` | no |
| G18 | `GlobalTheory.LocalData.isLocalField` | yes | 1 | 4 | `UpperTheory.FinalTheorems.everyCharacter` | no |
| G19 | `GlobalTheory.WeilM.thetaSum` | yes | 1 | 4 | `UpperTheory.FinalTheorems.everyCharacter` | no |
| G20 | `GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.IsFinMaps` | yes | 1 | 6 | `UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin` | no |
| G21 | `GlobalTheory.SquareComm.finRel` | yes | 1 | 8 | `UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound` | no |
| G22 | `GlobalTheory.SquareAgree.theta_kernels_agree_up_to_scalar` | yes | 13 | 10 | `GlobalTheory.T.twisted_theta_kernels_agree_up_to_scalar` | no |
| G23 | `GlobalTheory.ThK.Dbl.SiegelWeilStd` | yes | 1 | 7 | `UpperTheory.LiteratureTheorems.theta_integrals_agree_and_local_matching_of_literature` | no |
| G24 | `GlobalTheory.ThK.Dbl.IsGrowForm` | yes | 1 | 4 | `UpperTheory.FinalTheorems.everyCharacter` | no |
| G25 | `UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound` | yes | 451,610 | 7 | `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` | yes |
| G26 | `ChowFormHeightComparison₂.chow_form_height_comparison` | yes | 151 | 7 | `SelfIntersectionVolumeEstimates.topCovolSlim2_use_alt_alt` | no |
| G27 | `PositivityTheory.Xj7N.Inj.small_sections_injective_of_self_intersection_bound` | yes | 85 | 8 | `PositivityTheory.Xj7N.small_sections_injective` | no |
| G29 | `Formalism.MainNotions.ColumnSystems.Pf.key_minor_dvd` | yes | 1 | 9 | `Formalism.MainNotions.ColumnSystems.Pf.kW_ord` | no |
| G30 | `Formalism.F.slopeInequality_of` | yes | 3 | 14 | `Formalism.F.degree_le_rank_mul_maxSlope_of_injective` | no |
| G31 | `Formalism.LFunctionChainParameters.LChain.SizeData₂` | yes | 1 | 9 | `UpperTheory.Top.zero_free_all_of_green_v_win` | no |
| G32 | `Deduction.CharacterBalance.askExp` | yes | 36 | 16 | `Deduction.ch_balance` | no |
| G33 | `Formalism.LFunctionChainParameters.characterSumData.ortho_coset` | yes | 6 | 18 | `Formalism.LFunctionChainParameters.characterSumData.orthogonality_ramified` | no |
| G34 | `Deduction.CharacterBalanceMoves.core` | yes | 134 | 14 | `Deduction.ch_core` | no |
| G35 | `Formalism.LFunctionChainParameters.ThickSetMeanBounds.proposition_size_bound` | yes | 9 | 14 | `Deduction.ch_core` | no |
| G49 | `Formalism.BasicNotions.D7` | yes | 1 | 5 | `UpperTheory.FinalTheorems.everyCharacter_of_row` | no |
| G50 | `Formalism.BasicNotions.Ranks` | yes | 1 | 5 | `UpperTheory.FinalTheorems.everyCharacter_of_row` | no |
| G51 | `UpperTheory.Gal.Desc.weakAll` | yes | 2 | 6 | `UpperTheory.Gal.Desc.desc` | no |
| R01 | `Formalism.L2.Col.mem_localization_standardLattice` | yes | 1 | 6 | `UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin` | no |
| R02 | `GlobalTheory.T.powerValuationLowerBound_sum_pow_twelve` | yes | 4 | 15 | `GlobalTheory.ToricDenomRow.toricDenominator` | no |
| R03 | `GlobalTheory.FlagHodge.isUnit_allDet` | yes | 2 | 8 | `GlobalTheory.FlagHodge.lbIso_detOm_Llam` | no |
| R04 | `GlobalTheory.CenterLocU.cayley_unitary` | yes | 2 | 33 | `GlobalTheory.CenterLocU.scalar_of_comm_UJ` | no |
| R05 | `GlobalTheory.AdmGThreeRest.litBurnside_host` | yes | 1 | 20 | `GlobalTheory.AdmGThreeRest.main_alt_alt` | no |
| B01 | `UpperTheory.separable_of_newton_polygon` | yes | 29 | 8 | `_private.Development.AutomorphicArithmetic.IntegralCasts.CapelliIdentities.DoubleCosetSeparation.0.UpperTheory.Reformulated.B.DoubleCosetSeparation.sep` | no |
| B02 | `GlobalTheory.CompanionTheory.GE.Comb.restrict_alg` | yes | 77 | 13 | `GlobalTheory.T.artin_rees_closed_system` | no |
| B03 | `GroundTheory.Heights₂.Heights.ComplexSets.LinearNoetherNormalization.proof` | yes | 5 | 6 | `UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin` | no |

## Consumers

| ID | declaration | in cone | region | depth | immediate dominator | on trunk |
|---|---|---|---:|---:|---|---|
| A01 | `UpperTheory.Comparison₂.formB` | yes | 127 | 10 | `UpperTheory.Top.zeroFreeAll_of_topG` | no |
| A02 | `Formalism.HC.zeroFreeOn_of_tiedWin` | yes | 7 | 11 | `Formalism.HC.zeroFreeOn_of_tiedWin_cyc` | no |
| A03 | `Deduction.mellin_Gchi_of_ne_one` | yes | 11 | 15 | `Deduction.poleData_char` | no |
| A04 | `Deduction.poleData_char` | yes | 28 | 14 | `Deduction.poleData` | no |
| A05 | `Deduction.poleData_abstract` | yes | 4 | 15 | `Deduction.poleData_char` | no |
| A06 | `Deduction.lemmaL` | yes | 102 | 12 | `Deduction.zeroFree_of_rpow_window` | no |
| A07 | `Formalism.HC.Level.cyc` | yes | 1 | 9 | `UpperTheory.Top.zero_free_all_of_green_v_win` | no |
| A08 | `Deduction.lemmaL` | yes | 102 | 12 | `Deduction.zeroFree_of_rpow_window` | no |
| A09 | `Deduction.landau_window` | yes | 37 | 13 | `Deduction.lemmaL` | no |
| A10 | `Deduction.landau_tails` | yes | 5 | 15 | `Deduction.landau_window_key` | no |
| A11 | `Deduction.landau_window_key` | yes | 16 | 14 | `Deduction.landau_window` | no |
| A12 | `Deduction.landau_window` | yes | 37 | 13 | `Deduction.lemmaL` | no |
| A13 | `Deduction.landau_window` | yes | 37 | 13 | `Deduction.lemmaL` | no |
| A14 | `Deduction.landau_window` | yes | 37 | 13 | `Deduction.lemmaL` | no |
| A15 | `Deduction.lemmaL` | yes | 102 | 12 | `Deduction.zeroFree_of_rpow_window` | no |
| A16 | `Deduction.lemmaL` | yes | 102 | 12 | `Deduction.zeroFree_of_rpow_window` | no |
| A17 | `Claim.prim_zero` | no | | | | |
| A18 | `Claim.prim_reflect` | no | | | | |
| A19 | `Claim.prim_reflect` | no | | | | |
| A20 | `rhOfAll` | yes | 1,417,175 | 1 | `riemannHypothesis` | yes |
| A21 | `LFunction_ne_zero_of_half_lt_re` | no | | | | |
| G01 | `UpperTheory.T3.supplyOfAdmOf` | yes | 1,706 | 11 | `UpperTheory.Top.supplyOfAdm` | no |
| G02 | `UpperTheory.T3.supplyOfAdmOf` | yes | 1,706 | 11 | `UpperTheory.Top.supplyOfAdm` | no |
| G03 | `UpperTheory.Top.hostOfField` | yes | 830 | 11 | `UpperTheory.Top.supplyOfAdm` | no |
| G04 | `UpperTheory.Gal.Desc.desc` | yes | 11 | 5 | `UpperTheory.Gal.Desc.descOffT` | no |
| G05 | `UpperTheory.GalStar.Row0b` | yes | 1 | 4 | `UpperTheory.FinalTheorems.everyCharacter` | no |
| G06 | `UpperTheory.Gal.Int.galoisLocalGlobal_of_geometry_lift` | yes | 8,068 | 7 | `UpperTheory.Gal.Int.galoisLocalGlobalStrong_of_geometry_lift` | no |
| G07 | `UpperTheory.FinalTheorems.everyCharacter_of_row` | yes | 983,217 | 4 | `UpperTheory.FinalTheorems.everyCharacter` | yes |
| G08 | `PositivityTheory.Lit1.PTN.poitouTateNormalised_holds` | yes | 502 | 5 | `UpperTheory.FinalTheorems.everyCharacter_of_row` | no |
| G09 | `UpperTheory.V.FW.ferreroWashington` | yes | 348 | 11 | `UpperTheory.V.HV.DescentVanishingReductions.vwin_of_hypotheses_H_E_alt` | no |
| G10 | `UpperTheory.V.HV.sumIn` | yes | 75 | 16 | `UpperTheory.V.HV.pointHV_of_counts` | no |
| G11 | `UpperTheory.V.Win.partA` | yes | 11 | 14 | `UpperTheory.V.Win.thmBab_of` | no |
| G12 | `UpperTheory.V.Win.partA` | yes | 11 | 14 | `UpperTheory.V.Win.thmBab_of` | no |
| G13 | `UpperTheory.V.Z.J.count_i_of_printed_bound_k_kato_automorphy` | yes | 1,023 | 11 | `UpperTheory.V.HV.DescentVanishingReductions.vwin_of_hypotheses_H_E_alt` | no |
| G14 | `UpperTheory.V.HV.pointHV_of_counts` | yes | 205 | 15 | `UpperTheory.V.HV.thmHV_of_counts` | no |
| G15 | `UpperTheory.T3.supplyOfAdmOf` | yes | 1,706 | 11 | `UpperTheory.Top.supplyOfAdm` | no |
| G16 | `Formalism.FrobeniusOrbits.hostThickExists` | yes | 33 | 7 | `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` | no |
| G17 | `UpperTheory.Top.supplyOfAdm` | yes | 2,584 | 10 | `UpperTheory.Top.supplyChi` | no |
| G18 | `UpperTheory.Zero.LLC.recTExists` | yes | 595 | 4 | `UpperTheory.FinalTheorems.everyCharacter` | no |
| G19 | `GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.theta` | yes | 1 | 4 | `UpperTheory.FinalTheorems.everyCharacter` | no |
| G20 | `GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.IsMatched` | yes | 1 | 6 | `UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin` | no |
| G21 | `GlobalTheory.SquareSt.ThetaIntegralsAgree` | yes | 1 | 8 | `UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound` | no |
| G22 | `GlobalTheory.T.twisted_theta_kernels_agree_up_to_scalar` | yes | 14 | 9 | `GlobalTheory.SquareAgree.twisted_theta_integrals_agree` | no |
| G23 | `PositivityTheory.ThKR.theoremK_head2` | yes | 11,543 | 7 | `UpperTheory.LiteratureTheorems.theta_integrals_agree_and_local_matching_of_literature` | no |
| G24 | `GlobalTheory.ThK.Dbl.eisContinues_of_k` | yes | 3 | 8 | `UpperTheory.TP.tools_holds_k` | no |
| G25 | `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` | yes | 543,325 | 6 | `UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin` | yes |
| G26 | `SelfIntersectionVolumeEstimates.topCovolSlim2_use_alt_alt` | yes | 80,720 | 6 | `UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin` | no |
| G27 | `PositivityTheory.Xj7N.small_sections_injective` | yes | 318 | 7 | `SelfIntersectionVolumeEstimates.topCovolSlim2_use_alt_alt` | no |
| G29 | `Formalism.MainNotions.ColumnSystems.Pf.kW_ord` | yes | 5 | 8 | `Formalism.MainNotions.ColumnSystems.Pf.key3Ord` | no |
| G30 | `Formalism.F.degree_le_rank_mul_maxSlope_of_injective` | yes | 4 | 13 | `Formalism.F.slope_le_max_maxSlope` | no |
| G31 | `Formalism.MainNotions.ChainTied` | yes | 1 | 9 | `UpperTheory.Top.zero_free_all_of_green_v_win` | no |
| G32 | `Deduction.ch_balance` | yes | 66 | 15 | `Deduction.CharacterBalanceMoves.core` | no |
| G33 | `Formalism.LFunctionChainParameters.characterSumData.orthogonality_ramified` | yes | 8 | 17 | `Deduction.CharacterBalance.askExp` | no |
| G34 | `Deduction.ch_core` | yes | 197 | 13 | `UpperTheory.Comparison₂.core_gm` | no |
| G35 | `Deduction.ch_core` | yes | 197 | 13 | `UpperTheory.Comparison₂.core_gm` | no |
| G49 | `SelfIntersectionVolumeEstimates.SmallSectionsInject` | yes | 3 | 7 | `SelfIntersectionVolumeEstimates.topCovolSlim2_use_alt_alt` | no |
| G50 | `SelfIntersectionVolumeEstimates.SmallSectionsInject` | yes | 3 | 7 | `SelfIntersectionVolumeEstimates.topCovolSlim2_use_alt_alt` | no |
| G51 | `UpperTheory.Gal.Desc.desc` | yes | 11 | 5 | `UpperTheory.Gal.Desc.descOffT` | no |
| R01 | `GlobalTheory.TopStep.mem_stdAt` | yes | 1 | 7 | `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` | no |
| R02 | `GlobalTheory.ToricDenomRow.toricDenominator` | yes | 37 | 14 | `GlobalTheory.JoinFun.joinOut_of_lat` | no |
| R03 | `GlobalTheory.FlagHodge.lbIso_detOm_Llam` | yes | 27 | 7 | `SelfIntersectionVolumeEstimates.topCovolSlim2_use_alt_alt` | no |
| R04 | `GlobalTheory.CenterLocU.scalar_of_comm_UJ` | yes | 13 | 32 | `GlobalTheory.CenterLocU.center_scalar_loc` | no |
| R05 | `GlobalTheory.AdmGThreeRest.main_alt_alt` | yes | 2 | 19 | `GlobalTheory.T.admG3_of_isRankR_of_lStar_lt` | no |
| B01 | `_private.Development.AutomorphicArithmetic.IntegralCasts.CapelliIdentities.DoubleCosetSeparation.0.UpperTheory.Reformulated.B.DoubleCosetSeparation.sep` | yes | 43 | 7 | `UpperTheory.Reformulated.B.DoubleCosetSeparation.dcosSep` | no |
| B02 | `GlobalTheory.T.artin_rees_closed_system` | yes | 78 | 12 | `GlobalTheory.CompanionTheory.GE.statement_bot` | no |
| B03 | `GlobalTheory.CompanionTheory.VarLelong.regMassNearSmall` | yes | 318 | 6 | `UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin` | no |

## Dot's sample rows

- `dot-sample-github-operations-3rows.csv`, A01: whole record identical to the ledger's, byte for byte: yes; shared columns differing: none
- `dot-sample-github-operations-3rows.csv`, A19: whole record identical to the ledger's, byte for byte: yes; shared columns differing: none
- `dot-sample-github-operations-3rows.csv`, G23: whole record identical to the ledger's, byte for byte: yes; shared columns differing: none
- `dot-sample-arxiv-operations-3rows.csv`, A01: has further columns, so compared column by column; shared columns differing: none; `prerequisite_id` 519471, `consumer_id` 552455, as given (the file does not say what they number)
- `dot-sample-arxiv-operations-3rows.csv`, A19: has further columns, so compared column by column; shared columns differing: none; `prerequisite_id` 514583, `consumer_id` 514584, as given (the file does not say what they number)
- `dot-sample-arxiv-operations-3rows.csv`, G23: has further columns, so compared column by column; shared columns differing: none; `prerequisite_id` 700172, `consumer_id` 702927, as given (the file does not say what they number)

The full arXiv `operations.csv` was not in the inbox and was not used.

## Notes added after the run (written by hand, not by the tool)

The receipt's sha256 for this file is that of the tool's own output, as committed just before these notes.

- **Dot's example holds:** the A01 producer anchor, `ZeroFreeOfRpowWindow.lean#L11`, is
  `Deduction.zeroFree_of_rpow_window`.
- **Dot's two claims hold on our rerun:** 58 of 58 paper links equal the ledger's producers, and the 58 rows are
  56 distinct ordered pairs. As a check on the row join, the IDs printed on pages 19-21 (read with `pdftotext`,
  a check made once by hand) are the same 58 in the same order.
- **Outside `riemannHypothesis`'s cone:** seven anchors, five declarations: `Claim.factor_ne_zero`,
  `Claim.prim_zero`, `Claim.gamma_ne_zero`, `Claim.prim_reflect` (rows A17-A19, and A21's consumer is
  `LFunction_ne_zero_of_half_lt_re`, another of the export's headline theorems). Not being in this cone says
  nothing against an anchor; the export holds more than that one theorem's cone.
- An anchor is placed as the declaration holding its line. That does not say which part of the declaration, or
  which use of it, Askianakis's row is about.
- The files read were extracted to `D:/rh-archive-peek/askianakis/`; nothing was built or run from them. The
  paper's ancillary files were not fetched.
