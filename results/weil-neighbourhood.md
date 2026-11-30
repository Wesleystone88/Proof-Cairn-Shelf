# The Weil neighbourhood: which of these does `riemannHypothesis` reach?

Made by `tools/neighbourhood_lookup.py`, reading only. The list is section 2 of `claims/name-map.md` (sha256 `78950385da5d617f...`): declarations in the source copy whose own name contains Weil, Frobenius, etale, cohomology, Deligne or Lefschetz. Reached and hops come from the needed list of `results/stage4-reductor-first.json.gz` (uncompressed sha256 `0d444d3aa96f9426...`).

**Hops** is the length of a shortest chain of uses up to `riemannHypothesis`. **Reached means the proof term's dependencies mention it. It does not say the declaration carries any weight in the argument, and a name containing a word says nothing about what the declaration proves.**

## Read this first: the list covers only part of the release

The name map was made from our source copy, which holds 8,299 of the release's 175,187 `.lean`
files ([rh-source-count.md](rh-source-count.md)). So these 255 are **not** all such declarations
in the proof. What the rest of the release holds under these words is not counted here.

## Counts

| | |
|---|---|
| Declarations looked up | 255 |
| Reached | **154** |
| In the export but not reached | 0 |
| Not found in the export under either spelling | **101** |
| Of the reached: found under the private spelling | 3 |
| Found under both spellings | 0 |
| Hops of the reached | 9 to 36, median 25 |

**Not found** does not mean not reached by another name: the source scan tracks namespaces from the text and can spell a name wrongly. The export holds only what its roots depend on, so a declaration that nothing uses is not in it at all. 13 of the 101 not found share their last name part with some reached declaration; they are **not** counted as reached.

A separate one-off check on the whole export (2026-11-30): for **88** of the 101 not found, no
constant anywhere in the export, private ones included, has the same last name part. For the
other 13, some constant does, but none shares the last **two** parts. So wrong spelling is
unlikely to explain them.

## By matched word

| Word | Declarations | Reached |
|---|---|---|
| cohomology | 7 | 6 |
| deligne | 3 | 1 |
| etale | 25 | 12 |
| frobenius | 160 | 114 |
| lefschetz | 1 | 1 |
| weil | 61 | 21 |

## By folder (two levels under `src/`)

| Folder | Declarations | Reached |
|---|---|---|
| `Formalism/GL3MeanSquares` | 4 | 0 |
| `Formalism/LocalToGlobal` | 18 | 0 |
| `Formalism/PeriodIntegrals` | 44 | 20 |
| `Formalism/SharpRestriction` | 188 | 133 |
| `Formalism/SizeWindowBrackets` | 1 | 1 |

## The full table

In the order of the name map. Private spelling is marked.

| Kind | Declaration | File and line | Reached | Hops |
|---|---|---|---|---|
| def | `Formalism.HermitianLattices.IntegralLatticeDensity.ArithFrobenius` | src/Formalism/GL3MeanSquares/InvariantSeriesBidegreeOneOne.lean:285 | not in export |  |
| def | `Formalism.HermitianLattices.IntegralLatticeDensity.TeichFrobenius` | src/Formalism/GL3MeanSquares/InvariantSeriesBidegreeOneOne.lean:289 | not in export |  |
| def | `Formalism.HermitianLattices.ExpSeriesBivariate.FrobeniusSign` | src/Formalism/GL3MeanSquares/LegendreCoefficient.lean:103 | not in export |  |
| def | `Formalism.HermitianLattices.ExpSeriesBivariate.FrobeniusOrder` | src/Formalism/GL3MeanSquares/LegendreCoefficient.lean:135 | not in export |  |
| def | `Formalism.L2.GlobalTheoryTheory.GenusMassVolumes.WeilSiegelCM` | src/Formalism/LocalToGlobal/GlobalTheory/GL5/Statement.lean:31 | not in export |  |
| def | `Formalism.L2.GlobalTheoryTheory.GenusMassVolumes.WeilSiegelGauge` | src/Formalism/LocalToGlobal/GlobalTheory/GL5/Statement.lean:39 | not in export |  |
| def | `Formalism.L2.GlobalTheoryTheory.GenusMassVolumes.SiegelWeilPartOneFromWeil` | src/Formalism/LocalToGlobal/GlobalTheory/GL5/Statement.lean:95 | not in export |  |
| def | `Formalism.L2.GlobalTheoryTheory.GenusMassVolumes.SiegelWeilFamilyFromWeil` | src/Formalism/LocalToGlobal/GlobalTheory/GL5/Statement.lean:98 | not in export |  |
| theorem | `Formalism.L2.GlobalTheoryTheory.GenusMassVolumes.siegel_weil_part_one_of_weil_theorem` | src/Formalism/LocalToGlobal/GlobalTheory/GL5/VolumeAndDsigCompatOfCompatibleData.lean:10 | not in export |  |
| theorem | `Formalism.L2.GlobalTheoryTheory.LocalLatticeBases.frobenius_identities_no_kernel_of_clauses` | src/Formalism/LocalToGlobal/GlobalTheory/GL6/FrobeniusIdentitiesNoKernelOfClauses.lean:111 | not in export |  |
| theorem | `Formalism.L2.GlobalTheoryTheory.LocalLatticeBases.frobenius_no_kernel_of_frobenius_similitude` | src/Formalism/LocalToGlobal/GlobalTheory/GL6/FrobeniusNoKernelOfFrobeniusSimilitude.lean:211 | not in export |  |
| theorem | `Formalism.L2.GlobalTheoryTheory.LocalLatticeBases.frobenius_eq_dual_sum` | src/Formalism/LocalToGlobal/GlobalTheory/GL6/FrobeniusNoKernelOfHeckeRamified.lean:152 | not in export |  |
| theorem | `Formalism.L2.GlobalTheoryTheory.LocalLatticeBases.frobenius_diamond_character_sum` | src/Formalism/LocalToGlobal/GlobalTheory/GL6/FrobeniusNoKernelOfHeckeRamified.lean:162 | not in export |  |
| theorem | `Formalism.L2.GlobalTheoryTheory.LocalLatticeBases.frobenius_eq_D_gauss_of_dilation` | src/Formalism/LocalToGlobal/GlobalTheory/GL6/FrobeniusNoKernelOfHeckeRamified.lean:184 | not in export |  |
| theorem | `Formalism.L2.GlobalTheoryTheory.LocalLatticeBases.frobenius_class_form_similitude_of_hecke` | src/Formalism/LocalToGlobal/GlobalTheory/GL6/FrobeniusNoKernelOfHeckeRamified.lean:301 | not in export |  |
| theorem | `Formalism.L2.GlobalTheoryTheory.LocalLatticeBases.frobenius_no_kernel_of_hecke_ramified` | src/Formalism/LocalToGlobal/GlobalTheory/GL6/FrobeniusNoKernelOfHeckeRamified.lean:344 | not in export |  |
| theorem | `Formalism.L2.GlobalTheoryTheory.LocalLatticeBases.frobenius_no_kernel_of_hecke_ramified'` | src/Formalism/LocalToGlobal/GlobalTheory/GL6/FrobeniusNoKernelOfHeckeRamified.lean:423 | not in export |  |
| theorem | `Formalism.L2.GlobalTheoryTheory.LocalLatticeBases.frobenius_no_kernel_of_hecke_relations` | src/Formalism/LocalToGlobal/GlobalTheory/GL6/FrobeniusNoKernelOfHeckeRamified.lean:440 | not in export |  |
| theorem | `Formalism.L2.GlobalTheoryTheory.LocalLatticeBases.frobeniusNoKernelFamily_of_hecke_kerAtP` | src/Formalism/LocalToGlobal/GlobalTheory/GL6/PDnDil.lean:352 | not in export |  |
| def | `Formalism.L2.GlobalTheoryTheory.LocalLatticeBases.FrobeniusOperatorRelations` | src/Formalism/LocalToGlobal/GlobalTheory/GL6/Statement.lean:44 | not in export |  |
| def | `Formalism.L2.GlobalTheoryTheory.LocalLatticeBases.FrobeniusKernelClause` | src/Formalism/LocalToGlobal/GlobalTheory/GL6/Statement.lean:54 | not in export |  |
| def | `Formalism.L2.GlobalTheoryTheory.LocalLatticeBases.FrobeniusNoKernelFamily` | src/Formalism/LocalToGlobal/GlobalTheory/GL6/Statement.lean:82 | not in export |  |
| def | `PI.VolFromSW.VolumeDegenerateFromSiegelWeil` | src/Formalism/PeriodIntegrals/VolFromSW.lean:130 | not in export |  |
| def | `PI.WeilQuotMeas.WeilQuotient` | src/Formalism/PeriodIntegrals/WeilQuotMeas.lean:10 | not in export |  |
| theorem | `weil_measure_compat` | src/Formalism/PeriodIntegrals/OrbitalBoundsConclusion/MeasWCore.lean:4 | yes | 22 |
| theorem | `volume_stabilizer_from_siegel_weil` | src/Formalism/PeriodIntegrals/OrbitalBoundsConclusion/VolStabSW.lean:5 | not in export |  |
| theorem | `PI.weil_quotient_measure` | src/Formalism/PeriodIntegrals/OrbitalBoundsConclusion/WeilQuotMeas.lean:11 | not in export |  |
| theorem | `witt_frobenius_end` | src/Formalism/PeriodIntegrals/OrbitalBoundsConclusion/WittFrobeniusEnd.lean:6 | yes | 26 |
| def | `PI.AprimeInfW.WeilInf` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ArchimedeanOrbitMeasures/AinfValueOf.lean:50 | yes | 25 |
| theorem | `PI.AprimeInfW.weilInf_of` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ArchimedeanOrbitMeasures/WeilInfOf.lean:14 | yes | 24 |
| def | `PI.EF.frobeniusStickelbergerDetMulSigmaCube` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ExplicitFormula/LGrowthGamma.lean:68 | yes | 24 |
| def | `PI.GramFibrationFormulas.SiegelWeilPureFormula` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/LocalInductionFinitePlace.lean:77 | not in export |  |
| def | `PI.GramFibrationFormulas.SiegelWeilFibrationFormula` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/SiegelWeilFiniteVolumeCase.lean:17 | not in export |  |
| def | `PI.GramFibrationFormulas.SiegelWeilVolumeFormula` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/SiegelWeilFiniteVolumeCase.lean:37 | not in export |  |
| def | `PI.GramFibrationFormulas.SiegelWeilFiniteVolumeCase` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/SiegelWeilFiniteVolumeCase.lean:68 | not in export |  |
| def | `PI.GramFibrationFormulas.SiegelWeilDensityCase` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/SiegelWeilFiniteVolumeCase.lean:70 | not in export |  |
| def | `PI.GramFibrationFormulas.SiegelWeilPureFormCase` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/SiegelWeilFiniteVolumeCase.lean:74 | not in export |  |
| def | `PI.GramFibrationFormulas.SiegelWeilGlobalInduction` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/SiegelWeilFiniteVolumeCase.lean:77 | not in export |  |
| def | `PI.GramFibrationFormulas.WeilRepresentationIrreducible` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/WeilRepresentationIrreducible.lean:55 | not in export |  |
| def | `PI.GramFibrationFormulas.WeilOperatorsPreserveSchwartz` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/WeilRepresentationIrreducible.lean:64 | not in export |  |
| def | `PI.GramFibrationFormulas.WeilIndexFourierFormula` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/WeilRepresentationIrreducible.lean:93 | not in export |  |
| def | `PI.GramFibrationFormulas.RealGaussianWeilIndex` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/WeilRepresentationIrreducible.lean:121 | not in export |  |
| def | `PI.GramFibrationFormulas.WeilUnimodularityCriterion` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/WeilUnimodularityCriterion.lean:15 | not in export |  |
| theorem | `PI.ScRefExists.WB.weil_basis_existence` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/LatticeReferenceFrame/WeilBasisExistence.lean:64 | yes | 23 |
| theorem | `PI.LocMassTypW.weil_gen` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/LocalMassType/OmMeas.lean:44 | yes | 17 |
| theorem | `PI.ScMuExists.UnitaryGroupMassFormula.weil_of_bruhat` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/MeasureDecomposition/GenericWeilRepresentation.lean:118 | yes | 25 |
| theorem | `PI.ScMuExists.UnitaryGroupMassFormula.generic_weil_representation` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/MeasureDecomposition/GenericWeilRepresentation.lean:151 | yes | 24 |
| def | `PI.ScMuExists.UnitaryGroupMassFormula.GenWeil` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/MeasureDecomposition/InstDecomp.lean:47 | yes | 25 |
| lemma | `PI.QuotInvW.weil` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/QuotientInvariantMeasurability/MeasurableMmRight.lean:66 | yes | 17 |
| lemma | `PI.QuotInvW.weil_inv` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/QuotientInvariantMeasurability/MeasurableMmRight.lean:107 | yes | 17 |
| theorem | `PI.UnitaryGroupMassFormula.QuotNuSigma.sigmaFinite_of_weil` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/QuotientSigmaFiniteness/SigmaFiniteOfWeil.lean:57 | yes | 16 |
| def | `PI.Residue.ZetaLePow` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ResidueLatticeCount/HeckeLower.lean:15 | not in export |  |
| theorem | `PI.Residue.zetaLePow` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ResidueLatticeCount/NnrealOfEnnreal.lean:28 | not in export |  |
| theorem | `PI.VolStabSW.weil_orbit` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerOrbitVolume/ExStabSt.lean:31 | not in export |  |
| theorem | `PI.VolStabSW.weil_orbit_u` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerOrbitVolume/ExStabU.lean:185 | not in export |  |
| theorem | `PI.VolStabSW.FFHS.exists_algebraMap_eq_of_frobenius_fixed` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerOrbitVolume/LocDensFFIn.lean:100 | yes (private) | 25 |
| theorem | `PI.VolStabS.weil_orbit` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerVolume/ExStabSt.lean:31 | not in export |  |
| theorem | `PI.VolStabS.weil_orbit_u` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerVolume/ExStabU.lean:185 | yes | 25 |
| def | `QPK.LocWeil` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/WeilQuotientHaar/HaarExist.lean:66 | yes | 16 |
| theorem | `QPK.local_weil_representation` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/WeilQuotientHaar/LocalWeilRepresentation.lean:11 | yes | 15 |
| theorem | `QPK.weil_quotient_global_assumptions` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/WeilQuotientHaar/WeilQuotientGlobalAssumptions.lean:65 | yes | 15 |
| theorem | `PI.WeilQuotMeas.UnitaryGroupMassFormula.weilQuotient_of_parts` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/WeilQuotientMeasure/LintegralMulAvgComm.lean:72 | not in export |  |
| theorem | `PI.VolStabW.weil_orbit` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/WeilStabilizerVolume/ExStabSt.lean:31 | not in export |  |
| theorem | `PI.VolStabW.weil_orbit_u` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/WeilStabilizerVolume/ExStabU.lean:185 | not in export |  |
| theorem | `PI.WittUnramWork.map_frobenius'` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/WittUnramified/GhostComponentG.lean:178 | yes (private) | 19 |
| theorem | `PI.WittUnramWork.map_frobenius'` | src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/WittUnramified/WittUnramMain.lean:12 | yes (private) | 18 |
| theorem | `Formalism.MainNotions.J.frobenius_step_large_order` | src/Formalism/SharpRestriction/AdmissibleParameterJoins/GandSa.lean:72 | yes | 20 |
| theorem | `Formalism.MainNotions.J.two_readings_of_Frobenius` | src/Formalism/SharpRestriction/AdmissibleParameterJoins/GandSk.lean:47 | yes | 16 |
| theorem | `Formalism.MainNotions.BigCellDensity.weil_real` | src/Formalism/SharpRestriction/CuspSpanNormBounds/BigCellDensity.lean:251 | yes | 22 |
| theorem | `Formalism.MainNotions.BigCellDensity.weil_vec` | src/Formalism/SharpRestriction/CuspSpanNormBounds/BigCellDensity.lean:297 | yes | 21 |
| theorem | `Formalism.MainNotions.BigCellDensity.weil_L_gen` | src/Formalism/SharpRestriction/CuspSpanNormBounds/BigCellDensity.lean:396 | yes | 20 |
| def | `Formalism.MainNotions.CayleySignature.RallisSiegelWeilFormula` | src/Formalism/SharpRestriction/CuspSpanNormBounds/CayleySignature.lean:154 | not in export |  |
| def | `Formalism.MainNotions.S.UnitaryVolumeMass.congruence_at_split_frobenius_holds` | src/Formalism/SharpRestriction/CuspSpanNormBounds/CongruenceAtSplitFrobeniusHolds.lean:533 | yes | 17 |
| def | `Formalism.MainNotions.FrobeniusProjectedBounds.ConditionalUnprojectedFrobeniusBound` | src/Formalism/SharpRestriction/CuspSpanNormBounds/FrobeniusProjectedBounds.lean:202 | not in export |  |
| def | `Formalism.MainNotions.FrobeniusProjectedBounds.FamilyUnprojectedFrobenius` | src/Formalism/SharpRestriction/CuspSpanNormBounds/FrobeniusProjectedBounds.lean:284 | not in export |  |
| def | `Formalism.MainNotions.FrobeniusProjectedBounds.FamilyProjectedFrobenius` | src/Formalism/SharpRestriction/CuspSpanNormBounds/FrobeniusProjectedBounds.lean:287 | not in export |  |
| def | `Formalism.MainNotions.FrobeniusProjectedBounds.ConditionalFamilyUnprojectedFrobenius` | src/Formalism/SharpRestriction/CuspSpanNormBounds/FrobeniusProjectedBounds.lean:299 | not in export |  |
| structure | `Formalism.MainNotions.InterlacingSignCuts.Gm.WeilData` | src/Formalism/SharpRestriction/CuspSpanNormBounds/OscillatoryIntegralBounds.lean:2977 | not in export |  |
| field | `Formalism.MainNotions.InterlacingSignCuts.Gm.WeilData.weil` | src/Formalism/SharpRestriction/CuspSpanNormBounds/OscillatoryIntegralBounds.lean:2979 | not in export |  |
| theorem | `Formalism.MainNotions.InterlacingSignCuts.Gm.WeilData.scalar` | src/Formalism/SharpRestriction/CuspSpanNormBounds/OscillatoryIntegralBounds.lean:2994 | not in export |  |
| theorem | `Formalism.MainNotions.InterlacingSignCuts.Gm.WeilData.vector` | src/Formalism/SharpRestriction/CuspSpanNormBounds/OscillatoryIntegralBounds.lean:3043 | not in export |  |
| theorem | `Formalism.MainNotions.InterlacingSignCuts.Gm.weilBlock` | src/Formalism/SharpRestriction/CuspSpanNormBounds/OscillatoryIntegralBounds.lean:3613 | not in export |  |
| theorem | `Formalism.MainNotions.InterlacingSignCuts.Gm.weilLong` | src/Formalism/SharpRestriction/CuspSpanNormBounds/OscillatoryIntegralBounds.lean:3810 | not in export |  |
| theorem | `Formalism.MainNotions.FrobeniusProjectedBounds.integrality_of_commutation` | src/Formalism/SharpRestriction/CuspSpanNormBounds/ThresholdCubicInequalitySignPattern.lean:460 | not in export |  |
| theorem | `Formalism.MainNotions.FrobeniusProjectedBounds.fourth_hypothesis_of_lifting` | src/Formalism/SharpRestriction/CuspSpanNormBounds/ThresholdCubicInequalitySignPattern.lean:472 | not in export |  |
| theorem | `Formalism.MainNotions.FrobeniusProjectedBounds.sizes_bound_of_log_estimates` | src/Formalism/SharpRestriction/CuspSpanNormBounds/ThresholdCubicInequalitySignPattern.lean:1231 | not in export |  |
| theorem | `Formalism.MainNotions.FrobeniusProjectedBounds.restriction_dimension_of_division` | src/Formalism/SharpRestriction/CuspSpanNormBounds/ThresholdCubicInequalitySignPattern.lean:1241 | not in export |  |
| theorem | `Formalism.MainNotions.FrobeniusProjectedBounds.stabiliser_family_of_definite` | src/Formalism/SharpRestriction/CuspSpanNormBounds/ThresholdCubicInequalitySignPattern.lean:1290 | not in export |  |
| theorem | `Formalism.MainNotions.FrobeniusProjectedBounds.injectivity_family_of_theorem` | src/Formalism/SharpRestriction/CuspSpanNormBounds/ThresholdCubicInequalitySignPattern.lean:1304 | not in export |  |
| theorem | `Formalism.MainNotions.FrobeniusProjectedBounds.family_ev_bound_of_source` | src/Formalism/SharpRestriction/CuspSpanNormBounds/ThresholdCubicInequalitySignPattern.lean:1312 | not in export |  |
| theorem | `Formalism.MainNotions.FrobeniusProjectedBounds.norm_bound_family_of_theorem` | src/Formalism/SharpRestriction/CuspSpanNormBounds/ThresholdCubicInequalitySignPattern.lean:1316 | not in export |  |
| theorem | `Formalism.MainNotions.FrobeniusProjectedBounds.AdmF_of` | src/Formalism/SharpRestriction/CuspSpanNormBounds/ThresholdCubicInequalitySignPattern.lean:1438 | not in export |  |
| def | `Formalism.MainNotions.LeviCoordinates.cu_NObj.IsWeil` | src/Formalism/SharpRestriction/CuspSpanNormBounds/UnimodularSchurMeasures/CuspidalRangeOfReproUnipotent.lean:46 | not in export |  |
| def | `Formalism.MainNotions.LeviCoordinates.cu_NObj.IsWeilNull` | src/Formalism/SharpRestriction/CuspSpanNormBounds/UnimodularSchurMeasures/CuspidalRangeOfReproUnipotent.lean:534 | not in export |  |
| def | `Formalism.MainNotions.AbsolutelyIrreducibleSpan.FrobeniusExpansionCongruence` | src/Formalism/SharpRestriction/Divisibility/AbsolutelyIrreducibleSpan.lean:623 | not in export |  |
| def | `Formalism.MainNotions.CartierLocalBounds.LocD.CartierFrobeniusFormLocal` | src/Formalism/SharpRestriction/Divisibility/CartierLocalBounds.lean:342 | not in export |  |
| def | `Formalism.MainNotions.CartierLocalBounds.LocD.FrobeniusNormedRingLocal` | src/Formalism/SharpRestriction/Divisibility/CartierLocalBounds.lean:386 | not in export |  |
| def | `Formalism.MainNotions.sizeConstantAtParamsWeight.FrobeniusOrbitPlaceCountCondition` | src/Formalism/SharpRestriction/Divisibility/FlipOneTwo.lean:132 | not in export |  |
| def | `Formalism.MainNotions.sizeConstantAtParamsWeight.ThetaLevelCondition` | src/Formalism/SharpRestriction/Divisibility/FlipOneTwo.lean:140 | not in export |  |
| def | `Formalism.MainNotions.LocalQuadraticParts.FrobeniusExpansionCongruence` | src/Formalism/SharpRestriction/Divisibility/LocalQuadraticParts.lean:595 | yes | 15 |
| def | `Formalism.MainNotions.placeRankTwoOne.FrobeniusOrbitPlaceCount` | src/Formalism/SharpRestriction/Divisibility/PlaceRankTwoOne.lean:346 | not in export |  |
| def | `Formalism.MainNotions.ThetaNormsAndLinks.ThetaLevelPrimeIntegrality` | src/Formalism/SharpRestriction/Divisibility/ThetaNormsAndLinks.lean:172 | not in export |  |
| def | `Formalism.MainNotions.WeightDegreeSizes.EtaLengthDef` | src/Formalism/SharpRestriction/Divisibility/WeightDegreeSizes.lean:2406 | not in export |  |
| def | `Formalism.MainNotions.ZetaProductPairs.ThetaLevelsInE` | src/Formalism/SharpRestriction/Divisibility/ZetaProductPairs.lean:272 | not in export |  |
| def | `Formalism.MainNotions.ZetaProductPairs.ThetaLevelsStatement` | src/Formalism/SharpRestriction/Divisibility/ZetaProductPairs.lean:510 | not in export |  |
| def | `Formalism.MainNotions.ZetaProductPairs.ThetaLevelsFamily` | src/Formalism/SharpRestriction/Divisibility/ZetaProductPairs.lean:535 | not in export |  |
| def | `Formalism.MainNotions.ZetaProductPairs.ClosedThetaLevels` | src/Formalism/SharpRestriction/Divisibility/ZetaProductPairs.lean:553 | not in export |  |
| def | `Formalism.MainNotions.UnusedSlot33.FrobeniusOrbitParity` | src/Formalism/SharpRestriction/GlobalSchurBounds/ConclusionR7abs.lean:76 | not in export |  |
| def | `Formalism.MainNotions.UnusedSlot33.FrobeniusOrbitPlaceCount` | src/Formalism/SharpRestriction/GlobalSchurBounds/ConclusionR7abs.lean:94 | not in export |  |
| def | `Formalism.MainNotions.GL3Theta.StatementWeilPhase` | src/Formalism/SharpRestriction/GlobalSchurBounds/GL3Theta.lean:877 | not in export |  |
| def | `Formalism.MainNotions.GL3Theta.StatementWeilOnLattice` | src/Formalism/SharpRestriction/GlobalSchurBounds/GL3Theta.lean:878 | not in export |  |
| def | `Formalism.MainNotions.GL3Theta.StatementWeilCocycle` | src/Formalism/SharpRestriction/GlobalSchurBounds/GL3Theta.lean:879 | not in export |  |
| def | `Formalism.MainNotions.StandardLatticesGL3.WeilPairingGaloisAlt` | src/Formalism/SharpRestriction/GlobalSchurBounds/StandardLatticesGL3.lean:109 | yes | 18 |
| structure | `Formalism.MainNotions.StandardLatticesGL3.WeilO` | src/Formalism/SharpRestriction/GlobalSchurBounds/StandardLatticesGL3.lean:443 | yes | 9 |
| def | `Formalism.MainNotions.Ext.CutA.PAdicFrobeniusStickelberger` | src/Formalism/SharpRestriction/GlobalSchurBounds/GlobalRankLatticeProofs/UnitTraceSumBounds/AdditionIdentityOfSigmaFormulaUnit.lean:575 | yes | 15 |
| def | `Formalism.MainNotions.CornerGLContinuity.FrobeniusClassCompatibility` | src/Formalism/SharpRestriction/GrowthBounds/CornerGLContinuity.lean:130 | yes | 17 |
| def | `Formalism.MainNotions.flipOneThree.LocalLiftingAinfEtale` | src/Formalism/SharpRestriction/GrowthBounds/FlipOneThree.lean:318 | not in export |  |
| def | `Formalism.L2.FormalSeriesBounds.PowerSeriesFrobeniusCongruence` | src/Formalism/SharpRestriction/GrowthBounds/PowerSeriesFrobeniusCongruence.lean:36 | yes | 25 |
| def | `Formalism.MainNotions.tableLineDegreeFive.FrobeniusExpansionCongruence` | src/Formalism/SharpRestriction/GrowthBounds/TableLineDegreeFive.lean:206 | yes | 15 |
| theorem | `Formalism.MainNotions.G.TopChoiceBounds.family_order_statement_of_frobenius` | src/Formalism/SharpRestriction/GrowthBounds/TopChoiceBounds.lean:4443 | not in export |  |
| theorem | `Formalism.MainNotions.G.WittFrameLocaliserOrders.constant_coeff_frobenius_pow` | src/Formalism/SharpRestriction/GrowthBounds/WittFrameLocaliserOrders.lean:423 | yes | 23 |
| theorem | `Formalism.MainNotions.G.WittFrameLocaliserOrders.galois_field_frobenius_period` | src/Formalism/SharpRestriction/GrowthBounds/WittFrameLocaliserOrders.lean:435 | yes | 23 |
| theorem | `Formalism.MainNotions.G.WittFrameLocaliserOrders.frobenius_twisted_matrix_mul` | src/Formalism/SharpRestriction/GrowthBounds/WittFrameLocaliserOrders.lean:3589 | yes | 24 |
| theorem | `Formalism.MainNotions.AuxBlock8.Pf.St.frobenius_step_large_order` | src/Formalism/SharpRestriction/GrowthBounds/LogarithmicSums/PartnerCountOfCentral.lean:31 | yes | 24 |
| theorem | `Formalism.MainNotions.AuxBlock8.Pf.frobenius_step_large_order` | src/Formalism/SharpRestriction/GrowthBounds/LogarithmicSums/SlopeEstimateOfLemmaBSlopeLine.lean:80 | yes | 18 |
| theorem | `Formalism.MainNotions.FormalGroupSystem.Pf.frobenius_congruence_witt` | src/Formalism/SharpRestriction/GrowthBounds/MultisetValuation/FrobeniusCongruenceWitt.lean:80 | yes | 18 |
| def | `Formalism.MainNotions.SelectionLemmas.Pf.FrobeniusReductionProduct` | src/Formalism/SharpRestriction/GrowthBounds/SegmentDegree/ColumnWordReductionOfFour.lean:55 | yes | 18 |
| theorem | `Formalism.MainNotions.SelectionLemmas.Pf.frobenius_reduction_product` | src/Formalism/SharpRestriction/GrowthBounds/SegmentDegree/FrobeniusReductionProduct.lean:61 | yes | 17 |
| theorem | `Formalism.MainNotions.UnusedSlot80.arc_coordinates_of_frobenius` | src/Formalism/SharpRestriction/LevelLetterCocycles/ArcCoordinatesOfFrobeniusLevels.lean:11 | yes | 28 |
| theorem | `Formalism.MainNotions.UnusedSlot80.arc_coordinates_of_frobenius_levels` | src/Formalism/SharpRestriction/LevelLetterCocycles/ArcCoordinatesOfFrobeniusLevels.lean:16 | yes | 27 |
| def | `Formalism.MainNotions.ArcLiftingSetup.SaturationFrobeniusPullback` | src/Formalism/SharpRestriction/LevelLetterCocycles/ArcLiftingSetup.lean:521 | yes | 20 |
| theorem | `Formalism.MainNotions.LiftingTheory.frobenius_lifting` | src/Formalism/SharpRestriction/LevelLetterCocycles/BaseChangePreservesUnitaryOf.lean:4841 | yes | 14 |
| theorem | `Formalism.MainNotions.CrystallineLiftingBounds.frobenius_lifting` | src/Formalism/SharpRestriction/LevelLetterCocycles/BaseChangePreservesUnitaryOf.lean:4859 | not in export |  |
| theorem | `Formalism.MainNotions.UnusedSlot80.Split2.uniformizer_isUnit_etale` | src/Formalism/SharpRestriction/LevelLetterCocycles/CancelUnitMulUniformizerPow.lean:222 | yes | 33 |
| field | `Formalism.MainNotions.N.RowsAllN.frobenius_semilinearity_admitted` | src/Formalism/SharpRestriction/LevelLetterCocycles/ChainRows.lean:22 | not in export |  |
| theorem | `Formalism.MainNotions.UnusedSlot80.LevC.coprime_frobenius_uniformizer_powers` | src/Formalism/SharpRestriction/LevelLetterCocycles/CoprimeFrobeniusUniformizerPowers.lean:104 | yes | 36 |
| def | `Formalism.MainNotions.CrystallineLiftingInputs.FrobeniusExpansionCongruence` | src/Formalism/SharpRestriction/LevelLetterCocycles/CrystallineLiftingInputs.lean:369 | yes | 28 |
| theorem | `Formalism.MainNotions.N.Ln03.cyclotomicFrobeniusPowerSeries_X` | src/Formalism/SharpRestriction/LevelLetterCocycles/CyclotomicFrobeniusPowerSeriesX.lean:19 | yes | 22 |
| def | `Formalism.MainNotions.DeltaInvariantLattices.WachEtaleComparison` | src/Formalism/SharpRestriction/LevelLetterCocycles/DeltaInvariantLattices.lean:437 | yes | 16 |
| theorem | `Formalism.MainNotions.SumRepresentations.weil_deligne_clause_of_split` | src/Formalism/SharpRestriction/LevelLetterCocycles/ExistsInertiaCharpolyFactorOfTameType.lean:1057 | yes | 16 |
| theorem | `Formalism.MainNotions.SumRepresentations.weil_deligne_clause_of_decomposition` | src/Formalism/SharpRestriction/LevelLetterCocycles/ExistsInertiaCharpolyFactorOfTameType.lean:1121 | not in export |  |
| theorem | `Formalism.MainNotions.SumRepresentations.twisted_character_at_frobenius` | src/Formalism/SharpRestriction/LevelLetterCocycles/ExistsInertiaCharpolyFactorOfTameType.lean:1430 | yes | 15 |
| def | `Formalism.MainNotions.UnusedSlot80.FiltrationPropertiesEtale` | src/Formalism/SharpRestriction/LevelLetterCocycles/FiltrationSaturationKiller.lean:13 | yes | 20 |
| def | `Formalism.MainNotions.UnusedSlot80.SaturationEtale` | src/Formalism/SharpRestriction/LevelLetterCocycles/FiltrationSaturationKiller.lean:44 | yes | 20 |
| def | `Formalism.MainNotions.UnusedSlot80.SaturationTheoremEtale` | src/Formalism/SharpRestriction/LevelLetterCocycles/FiltrationSaturationKiller.lean:45 | yes | 23 |
| def | `Formalism.MainNotions.UnusedSlot80.FirstFiltrationEtale` | src/Formalism/SharpRestriction/LevelLetterCocycles/FiltrationSaturationKiller.lean:52 | yes | 20 |
| def | `Formalism.MainNotions.UnusedSlot80.FirstFiltrationTheoremEtale` | src/Formalism/SharpRestriction/LevelLetterCocycles/FiltrationSaturationKiller.lean:53 | yes | 23 |
| def | `Formalism.MainNotions.UnusedSlot80.SecondFiltrationEtale` | src/Formalism/SharpRestriction/LevelLetterCocycles/FiltrationSaturationKiller.lean:59 | yes | 20 |
| theorem | `Formalism.MainNotions.WachCoordinates.Br.frobenius_cocycle_map` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusCocycleOfRhoData.lean:118 | yes | 23 |
| theorem | `Formalism.MainNotions.WachCoordinates.Br.frobenius_cocycle_of_rho_data` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusCocycleOfRhoData.lean:130 | yes | 23 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.S9.ExtensionLemmaAlt.Step2A.frobenius_lift_identity` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusDifferenceIdentity.lean:115 | yes | 28 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.S9.ExtensionLemmaAlt.Step2A.frobenius_difference_identity` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusDifferenceIdentity.lean:137 | yes | 28 |
| theorem | `Formalism.MainNotions.UnusedSlot80.wach_cocycle_class_mem_latticeFiniteCohomology` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusIterateUniformizerUnitProducts.lean:58 | yes | 25 |
| theorem | `Formalism.MainNotions.UnusedSlot80.frobenius_iterate_uniformizer_unit_products` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusIterateUniformizerUnitProducts.lean:91 | yes | 25 |
| theorem | `Formalism.MainNotions.UnusedSlot80.wach_cohomology_class_unramified_functor` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusIterateUniformizerUnitProducts.lean:138 | yes | 24 |
| theorem | `Formalism.MainNotions.UnusedSlot80.wach_cohomology_class_at_functor` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusIterateUniformizerUnitProducts.lean:149 | yes | 24 |
| theorem | `Formalism.MainNotions.UnusedSlot80.wach_cohomology_class_unramified_case` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusIterateUniformizerUnitProducts.lean:170 | yes | 23 |
| theorem | `Formalism.MainNotions.UnusedSlot80.cohomology_class_unramified_statement` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusIterateUniformizerUnitProducts.lean:178 | yes | 22 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.Asm.frobenius_lift_lemmas_general` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusLiftLemmasOfAdmitted.lean:67 | yes | 27 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.Asm.frobenius_lift_lemmas_of_admitted` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusLiftLemmasOfAdmitted.lean:251 | yes | 26 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.Sh.frobenius_idempotent_shift` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusMemPullbackOfInvariant.lean:41 | yes | 28 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.Sh.frobeniusA_natCast_pow` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusMemPullbackOfInvariant.lean:63 | yes | 28 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.Sh.frobenius_mem_pullback_of_invariant` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusMemPullbackOfInvariant.lean:124 | yes | 29 |
| theorem | `Formalism.MainNotions.LiftingTheory.pullback_projection_frobenius` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusPowUniformizerFactorisation.lean:393 | yes | 20 |
| theorem | `Formalism.MainNotions.LiftingTheory.frobenius_factor_mem_ideal` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusPowUniformizerFactorisation.lean:2410 | yes | 19 |
| theorem | `Formalism.MainNotions.LiftingTheory.frobenius_pow_uniformizer_factorisation` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusPowUniformizerFactorisation.lean:2420 | yes | 19 |
| theorem | `Formalism.MainNotions.LiftingTheory.valuation_decomposition_frobenius_pow` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusPowUniformizerFactorisation.lean:2521 | yes | 19 |
| theorem | `Formalism.MainNotions.LiftingTheory.frobenius_q_pow_mem_letter` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusPowUniformizerFactorisation.lean:3530 | yes | 22 |
| theorem | `Formalism.MainNotions.LiftingTheory.q_pow_smul_mem_frobenius_span` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusPowUniformizerFactorisation.lean:3541 | yes | 22 |
| theorem | `Formalism.MainNotions.CrystallineLiftingInputs.Tools.frobenius_power_congruence_local` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusPowerCongruenceOfAdmitted.lean:713 | yes | 27 |
| theorem | `Formalism.MainNotions.CrystallineLiftingInputs.Tools.frobenius_power_congruence_of_admitted` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusPowerCongruenceOfAdmitted.lean:720 | yes | 27 |
| theorem | `Formalism.MainNotions.UnusedSlot80.CrC.frobenius_power_zero_eq_q` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusPowerZeroEqQ.lean:30 | yes | 31 |
| theorem | `Formalism.MainNotions.N.Ln17.frobenius_statement_of_inputs` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusStatementOfFontaine.lean:197 | yes | 26 |
| theorem | `Formalism.MainNotions.N.Ln17.frobenius_statement_of_fontaine` | src/Formalism/SharpRestriction/LevelLetterCocycles/FrobeniusStatementOfFontaine.lean:218 | yes | 24 |
| def | `Formalism.MainNotions.RamifiedCoefficientChains.S9.ExtensionLemmaAlt.Step2I.frobeniusShiftDefectOfLiftCorrection` | src/Formalism/SharpRestriction/LevelLetterCocycles/GammaSubCocycleComponent.lean:36 | yes | 28 |
| def | `Formalism.MainNotions.RamifiedCoefficientChains.S9.ExtensionLemmaAlt.Step2I.frobeniusSquareDefectOfLiftCorrection` | src/Formalism/SharpRestriction/LevelLetterCocycles/GammaSubCocycleComponent.lean:40 | yes | 28 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.S9.ExtensionLemmaAlt.Step2I.cocycleY_eq_frobenius_add` | src/Formalism/SharpRestriction/LevelLetterCocycles/GammaSubCocycleComponent.lean:85 | yes | 28 |
| theorem | `Formalism.MainNotions.CrystallineLiftingInputs.truncatedSeriesData.gamma_sub_of_frobenius_power` | src/Formalism/SharpRestriction/LevelLetterCocycles/HermFlagUnipotentAnisotropicVectorSubMem.lean:458 | yes | 29 |
| theorem | `Formalism.MainNotions.CrystallineLiftingInputs.truncatedSeriesData.linear_of_frobenius_power` | src/Formalism/SharpRestriction/LevelLetterCocycles/HermFlagUnipotentAnisotropicVectorSubMem.lean:619 | yes | 29 |
| theorem | `Formalism.MainNotions.CrystallineLiftingInputs.truncatedSeriesData.uniformizer_dvd_of_frobenius_power` | src/Formalism/SharpRestriction/LevelLetterCocycles/HermFlagUnipotentAnisotropicVectorSubMem.lean:744 | yes | 29 |
| theorem | `Formalism.MainNotions.N.Pv.LocalLengthBound.frobenius_smul_series` | src/Formalism/SharpRestriction/LevelLetterCocycles/IdempotentMemInvariantsLetter.lean:631 | yes | 30 |
| theorem | `Formalism.MainNotions.N.Pv.LocalLengthBound.frobenius_pow_smul_series` | src/Formalism/SharpRestriction/LevelLetterCocycles/IdempotentMemInvariantsLetter.lean:635 | yes | 31 |
| theorem | `Formalism.MainNotions.N.Pv.LocalLengthBound.frobenius_pow_gamma_comm` | src/Formalism/SharpRestriction/LevelLetterCocycles/IdempotentMemInvariantsLetter.lean:647 | yes | 30 |
| theorem | `Formalism.MainNotions.N.Pv.LocalLengthBound.frobenius_idempotent_succ` | src/Formalism/SharpRestriction/LevelLetterCocycles/IdempotentMemInvariantsLetter.lean:781 | yes | 31 |
| theorem | `Formalism.MainNotions.N.Pv.LocalLengthBound.frobenius_shifts_idempotent` | src/Formalism/SharpRestriction/LevelLetterCocycles/IdempotentMemInvariantsLetter.lean:789 | yes | 30 |
| theorem | `Formalism.MainNotions.N.Pv.LocalLengthBound.frobenius_sq_mem_pullback` | src/Formalism/SharpRestriction/LevelLetterCocycles/IdempotentMemInvariantsLetter.lean:794 | yes | 30 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.S9.ExtensionLemmaAlt.Step2L.frobenius_letter_shift` | src/Formalism/SharpRestriction/LevelLetterCocycles/InvariantLetterIdempotentOfFixed.lean:39 | yes | 29 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.S9.ExtensionLemmaAlt.Step2L.gamma_frobenius_comm` | src/Formalism/SharpRestriction/LevelLetterCocycles/InvariantLetterIdempotentOfFixed.lean:46 | yes | 29 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.S9.ExtensionLemmaAlt.Step2L.gammaD_frobenius_comm` | src/Formalism/SharpRestriction/LevelLetterCocycles/InvariantLetterIdempotentOfFixed.lean:48 | yes | 28 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.S9.ExtensionLemmaAlt.Step2L.invariantLetter_frobenius_succ` | src/Formalism/SharpRestriction/LevelLetterCocycles/InvariantLetterIdempotentOfFixed.lean:55 | yes | 28 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.S9.ExtensionLemmaAlt.Step2L.frobenius_mem_pullback_one` | src/Formalism/SharpRestriction/LevelLetterCocycles/InvariantLetterIdempotentOfFixed.lean:114 | yes | 28 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.S9.ExtensionLemmaAlt.Step2L.frobeniusPoly_smul_mem_lattice` | src/Formalism/SharpRestriction/LevelLetterCocycles/InvariantLetterIdempotentOfFixed.lean:118 | yes | 28 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.S9.ExtensionLemmaAlt.Step2L.uniformizerLattice_frobenius` | src/Formalism/SharpRestriction/LevelLetterCocycles/InvariantLetterIdempotentOfFixed.lean:127 | yes | 28 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.S9.ExtensionLemmaAlt.Step2L.frobeniusSpan_le_pullback` | src/Formalism/SharpRestriction/LevelLetterCocycles/InvariantLetterIdempotentOfFixed.lean:154 | yes | 29 |
| def | `Formalism.MainNotions.InvariantsGenerators.HerrExtensionEtale` | src/Formalism/SharpRestriction/LevelLetterCocycles/InvariantsGenerators.lean:73 | yes | 20 |
| def | `Formalism.MainNotions.InvariantsGenerators.HerrExtensionEtaleTheorem` | src/Formalism/SharpRestriction/LevelLetterCocycles/InvariantsGenerators.lean:79 | not in export |  |
| def | `Formalism.MainNotions.RamifiedCoefficientChains.LatticeFiniteCohomologyGeneratorBound` | src/Formalism/SharpRestriction/LevelLetterCocycles/LatticeFiniteCohomologyGeneratorBound.lean:169 | yes | 31 |
| theorem | `Formalism.MainNotions.UnusedSlot80.UGen.uniformizer_isUnit_etale` | src/Formalism/SharpRestriction/LevelLetterCocycles/LatticeMembershipAevalUniformizer.lean:24 | yes | 34 |
| theorem | `Formalism.MainNotions.UnusedSlot80.LevM.first_factor_power_isUnit_etale` | src/Formalism/SharpRestriction/LevelLetterCocycles/LevelSeriesFirstFactorOrderOne.lean:209 | yes | 29 |
| theorem | `Formalism.MainNotions.LatticeVariant.stmt_of_frobenius` | src/Formalism/SharpRestriction/LevelLetterCocycles/LinearIndependentSmulOfNeZero.lean:2236 | not in export |  |
| theorem | `Formalism.MainNotions.LatticeVariant.arbitrary_lattice_of_frobenius` | src/Formalism/SharpRestriction/LevelLetterCocycles/LinearIndependentSmulOfNeZero.lean:2240 | not in export |  |
| theorem | `Formalism.MainNotions.LatticeVariant.abstract_form_of_frobenius` | src/Formalism/SharpRestriction/LevelLetterCocycles/LinearIndependentSmulOfNeZero.lean:2243 | not in export |  |
| theorem | `Formalism.MainNotions.LatticeVariant.frobenius_lifting` | src/Formalism/SharpRestriction/LevelLetterCocycles/LinearIndependentSmulOfNeZero.lean:2640 | not in export |  |
| theorem | `Formalism.MainNotions.CrystallineLiftingInputs.Tools.Frobenius_divisibility_unique_solution` | src/Formalism/SharpRestriction/LevelLetterCocycles/LocalClauseOfFrobeniusHyps.lean:127 | yes | 29 |
| theorem | `Formalism.MainNotions.CrystallineLiftingInputs.Tools.local_clause_of_frobenius_hyps` | src/Formalism/SharpRestriction/LevelLetterCocycles/LocalClauseOfFrobeniusHyps.lean:1008 | yes | 27 |
| def | `Formalism.MainNotions.LocalSituation.LocalLiftingAinfEtale` | src/Formalism/SharpRestriction/LevelLetterCocycles/LocalSituation.lean:575 | not in export |  |
| def | `Formalism.MainNotions.LocalSituation.LocalLiftingWachEtale` | src/Formalism/SharpRestriction/LevelLetterCocycles/LocalSituation.lean:583 | not in export |  |
| def | `Formalism.MainNotions.PairedCharacterCondition.DeligneLusztigSeriesSupport` | src/Formalism/SharpRestriction/LevelLetterCocycles/PairedCharacterCondition.lean:296 | not in export |  |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.S9.q_pow_smul_frobenius_mem'` | src/Formalism/SharpRestriction/LevelLetterCocycles/PullbackLevelTwoToOne.lean:117 | yes | 30 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.S9.q_pow_smul_frobenius_mem` | src/Formalism/SharpRestriction/LevelLetterCocycles/QPowSmulFrobeniusMem.lean:54 | yes | 29 |
| theorem | `Formalism.MainNotions.BlochKatoDuality.frobenius_lifting` | src/Formalism/SharpRestriction/LevelLetterCocycles/RamificationTwoAndConjugationAtQAndD.lean:1365 | not in export |  |
| theorem | `Formalism.MainNotions.UnusedSlot80.Relay2.frobenius_uniformizer_pow_dvd` | src/Formalism/SharpRestriction/LevelLetterCocycles/RelayGeneralCaseOfAdmissible.lean:800 | yes | 30 |
| theorem | `Formalism.MainNotions.WachCoordinates.Br.frobenius_uniformizer_identity` | src/Formalism/SharpRestriction/LevelLetterCocycles/RingConditionOfDeltaInvariants.lean:292 | yes | 25 |
| theorem | `Formalism.MainNotions.WachCoordinates.Br.fourth_lefschetz_of_first` | src/Formalism/SharpRestriction/LevelLetterCocycles/RingConditionOfDeltaInvariants.lean:325 | yes | 25 |
| theorem | `Formalism.MainNotions.RamifiedCoefficientChains.Sh.ZT.frobeniusPoly_eq_evalZero` | src/Formalism/SharpRestriction/LevelLetterCocycles/RingHypothesesOfCrystalline.lean:665 | yes | 29 |
| def | `Formalism.MainNotions.tableLineDegreeTwo.FrobeniusExpansionCongruence` | src/Formalism/SharpRestriction/LevelLetterCocycles/TableLineDegreeTwo.lean:473 | yes | 20 |
| theorem | `Formalism.MainNotions.UnusedSlot80.WachFrobeniusLattice.wach_frobenius_divisibility_unique_solution` | src/Formalism/SharpRestriction/LevelLetterCocycles/WachFrobeniusLatticeUnramifiedFunctor.lean:257 | yes | 26 |
| theorem | `Formalism.MainNotions.UnusedSlot80.WachFrobeniusLattice.wach_frobenius_divisibility_ringA` | src/Formalism/SharpRestriction/LevelLetterCocycles/WachFrobeniusLatticeUnramifiedFunctor.lean:408 | yes | 25 |
| theorem | `Formalism.MainNotions.UnusedSlot80.WachFrobeniusLattice.wach_frobenius_lattice_unramified_functor` | src/Formalism/SharpRestriction/LevelLetterCocycles/WachFrobeniusLatticeUnramifiedFunctor.lean:433 | yes | 24 |
| theorem | `Formalism.MainNotions.UnusedSlot80.WachFrobeniusLattice.wach_frobenius_lattice_at_functor` | src/Formalism/SharpRestriction/LevelLetterCocycles/WachFrobeniusLatticeUnramifiedFunctor.lean:494 | yes | 24 |
| theorem | `Formalism.MainNotions.UnusedSlot80.wach_frobenius_lattice_unramified_case` | src/Formalism/SharpRestriction/LevelLetterCocycles/WachFrobeniusLatticeUnramifiedFunctor.lean:553 | yes | 23 |
| theorem | `Formalism.MainNotions.UnusedSlot80.firstFiltrationTheoremEtale` | src/Formalism/SharpRestriction/LevelLetterCocycles/WachFrobeniusLatticeUnramifiedFunctor.lean:560 | yes | 22 |
| theorem | `Formalism.MainNotions.N.Ln34.frobenius_uniformiser_wach` | src/Formalism/SharpRestriction/LevelLetterCocycles/DvrLatticeRank/FrobPiNPf.lean:206 | yes | 27 |
| theorem | `Formalism.MainNotions.N.Ln34.frobenius_span_decomposition` | src/Formalism/SharpRestriction/LevelLetterCocycles/DvrLatticeRank/FrobeniusSpanDecomposition.lean:32 | yes | 29 |
| theorem | `Formalism.MainNotions.N.Ln34.frobenius_span_exact_lift` | src/Formalism/SharpRestriction/LevelLetterCocycles/DvrLatticeRank/FrobeniusSpanDecomposition.lean:57 | yes | 28 |
| theorem | `Formalism.MainNotions.N.Ln34.frobenius_span_exact_local` | src/Formalism/SharpRestriction/LevelLetterCocycles/DvrLatticeRank/FrobeniusSpanDecomposition.lean:90 | yes | 27 |
| theorem | `Formalism.MainNotions.N.Ln03.Pf.frobeniusCoeff_mem_letter` | src/Formalism/SharpRestriction/LevelLetterCocycles/LevelKernelDetection/FrobeniusCoeffSupportBddBelow.lean:25 | yes | 27 |
| def | `Formalism.MainNotions.N.Ln03.Pf.frobeniusCoeff` | src/Formalism/SharpRestriction/LevelLetterCocycles/LevelKernelDetection/FrobeniusCoeffSupportBddBelow.lean:34 | yes | 26 |
| theorem | `Formalism.MainNotions.N.Ln03.Pf.frobeniusCoeff_low_eq_zero` | src/Formalism/SharpRestriction/LevelLetterCocycles/LevelKernelDetection/FrobeniusCoeffSupportBddBelow.lean:39 | yes | 27 |
| theorem | `Formalism.MainNotions.N.Ln03.Pf.frobeniusCoeff_support_bddBelow` | src/Formalism/SharpRestriction/LevelLetterCocycles/LevelKernelDetection/FrobeniusCoeffSupportBddBelow.lean:47 | yes | 28 |
| theorem | `Formalism.MainNotions.N.Ln03.Pf.frobenius_iterate_base` | src/Formalism/SharpRestriction/LevelLetterCocycles/LevelKernelDetection/FrobeniusCoeffSupportBddBelow.lean:87 | yes | 29 |
| theorem | `Formalism.MainNotions.N.Ln03.Pf.product_frobenius_Q_pow` | src/Formalism/SharpRestriction/LevelLetterCocycles/LevelKernelDetection/FrobeniusCoeffSupportBddBelow.lean:94 | yes | 28 |
| theorem | `Formalism.MainNotions.N.Ln03.Pf.frobenius_iterate_eq_prod` | src/Formalism/SharpRestriction/LevelLetterCocycles/LevelKernelDetection/FrobeniusCoeffSupportBddBelow.lean:105 | yes | 28 |
| theorem | `Formalism.MainNotions.N.Ln03.Pf.coord_t_frobenius_iterate` | src/Formalism/SharpRestriction/LevelLetterCocycles/LevelKernelDetection/FrobeniusCoeffSupportBddBelow.lean:117 | yes | 27 |
| theorem | `Formalism.MainNotions.N.Ln03.Pf.galois_action_frobenius_comm` | src/Formalism/SharpRestriction/LevelLetterCocycles/LevelKernelDetection/GaloisActionFrobeniusComm.lean:23 | yes | 29 |
| theorem | `Formalism.MainNotions.N.Ln03.Pf.scalar_mul_frobenius_comm` | src/Formalism/SharpRestriction/LevelLetterCocycles/LevelKernelDetection/GaloisActionFrobeniusComm.lean:32 | yes | 29 |
| theorem | `Formalism.MainNotions.N.Ln03.Pf.frobenius_maps_letter_succ` | src/Formalism/SharpRestriction/LevelLetterCocycles/LevelKernelDetection/GaloisActionFrobeniusComm.lean:42 | yes | 28 |
| theorem | `Formalism.MainNotions.N.Ln03.Pf.frobenius_pow_maps_letter` | src/Formalism/SharpRestriction/LevelLetterCocycles/LevelKernelDetection/GaloisActionFrobeniusComm.lean:56 | yes | 27 |
| theorem | `Formalism.MainNotions.N.Ln03.Pf.lambda_coe_eq_frobenius_pow` | src/Formalism/SharpRestriction/LevelLetterCocycles/LevelKernelDetection/GaloisActionFrobeniusComm.lean:76 | yes | 25 |
| theorem | `Formalism.MainNotions.N.Pv.LocalLengthBound.frobenius_sq_bound_at_zero` | src/Formalism/SharpRestriction/LevelLetterCocycles/QuotientImageDivisibility/FrobeniusSqBoundOfLocal.lean:24 | yes | 28 |
| theorem | `Formalism.MainNotions.N.Pv.LocalLengthBound.frobenius_sq_bound_of_local` | src/Formalism/SharpRestriction/LevelLetterCocycles/QuotientImageDivisibility/FrobeniusSqBoundOfLocal.lean:55 | yes | 27 |
| theorem | `Formalism.MainNotions.N.Pv.LocalLengthBound.frobenius_sq_comparison_letter` | src/Formalism/SharpRestriction/LevelLetterCocycles/QuotientImageDivisibility/FrobeniusSqComparisonLetter.lean:32 | yes | 29 |
| theorem | `Formalism.MainNotions.N.Pv.LocalLengthBound.frobenius_sq_mem_lattice_image` | src/Formalism/SharpRestriction/LevelLetterCocycles/QuotientImageDivisibility/FrobeniusSqComparisonLetter.lean:44 | yes | 29 |
| theorem | `Formalism.MainNotions.N.Pv.LocalLengthBound.frobenius_sq_bound_at` | src/Formalism/SharpRestriction/LevelLetterCocycles/QuotientImageDivisibility/FrobeniusSqComparisonLetter.lean:54 | yes | 28 |
| theorem | `Formalism.MainNotions.N.Pv.LocalLengthBound.frobenius_uniformizer_pow_dvd` | src/Formalism/SharpRestriction/LevelLetterCocycles/QuotientImageDivisibility/FrobeniusUniformizerPowDvd.lean:57 | yes | 26 |
| theorem | `Formalism.MainNotions.N.Pv.LocalLengthBound.frobenius_sq_letter_shift` | src/Formalism/SharpRestriction/LevelLetterCocycles/QuotientImageDivisibility/LengthBoundOfHypotheses.lean:94 | yes | 29 |
| theorem | `Formalism.MainNotions.N.Ln17.frobenius_vector_succ` | src/Formalism/SharpRestriction/LevelLetterCocycles/RepresentationCongruences/FinrankEqOneOfBijectiveBis.lean:91 | yes | 34 |
| theorem | `Formalism.MainNotions.N.Ln17.frobenius_vector_add` | src/Formalism/SharpRestriction/LevelLetterCocycles/RepresentationCongruences/FinrankEqOneOfBijectiveBis.lean:99 | yes | 33 |
| theorem | `Formalism.MainNotions.N.Ln17.frobenius_vector_mem_dcris` | src/Formalism/SharpRestriction/LevelLetterCocycles/RepresentationCongruences/FinrankEqOneOfBijectiveBis.lean:106 | yes | 33 |
| theorem | `Formalism.MainNotions.N.FrobeniusPowerSeries.frobenius_relation_combination` | src/Formalism/SharpRestriction/LevelLetterCocycles/RepresentationCongruences/FrobeniusRelationCombination.lean:29 | yes | 35 |
| theorem | `Formalism.MainNotions.N.Ln17.frobenius_pow_mem_pullback` | src/Formalism/SharpRestriction/LevelLetterCocycles/RepresentationCongruences/SmulPowDifferenceIdentity.lean:115 | yes | 34 |
| theorem | `Formalism.MainNotions.N.Ln17.inFP_frobenius_pow` | src/Formalism/SharpRestriction/LevelLetterCocycles/RepresentationCongruences/SmulPowDifferenceIdentity.lean:124 | yes | 33 |
| field | `Formalism.BasicNotions.VDataX.finiteCohomology` | src/Formalism/SharpRestriction/ValuationFrobeniusEpsilon/InstLocalRingSymplecticCoefficients.lean:1301 | not in export |  |
| def | `Formalism.MainNotions.V.Pf.V3.LengthBoundAtFrobenius` | src/Formalism/SharpRestriction/ValuationFrobeniusEpsilon/LeastPrimeTwists/StrictlyAntitoneWeights/GaussianCaseFreeExponents.lean:233 | not in export |  |
| theorem | `Formalism.LFunctionChainParameters.LHost.frobenius_unit_spec` | src/Formalism/SizeWindowBrackets/ChainSlopeWindows/GaloisMapComplexConjugation.lean:64 | yes | 16 |
