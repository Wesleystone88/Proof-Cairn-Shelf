# The Fact inputs in the original archive

Run 2 December 2026 by Claude Code, after `results/fact-audit-prereg.md` (committed and pushed first, `4b977c6`; not edited). Counted with `tools/fact_audit.py` (new, on this branch; it imports the expression walker from `tools/literature_bundles.py`, copied here from the `literature-bundles` branch; no test beyond this run yet, so Codex's review is wanted) on our index of the original export (`D:\rh-index-pcs1`, fingerprint `5a4ed377f5628622…`) and Mathlib's name list (`D:\mathlib-names\mathlib-modules.tsv`, sha256 `37243213…`; it holds Init, Std and Lean names too, so one lookup covers "Mathlib's list" and "Lean's core"). Full output: `D:\fact-audit\l2.json` (sha256 `a577e0ba3e0db01b59e1835b833db1accc80390ab1b4896d624d7bcab5176641`).

## Result

**E1: NOT HELD.** The claim is 54. The count of Fact constants (type's head constant `Fact` once leading binders are peeled) is **between 640 and 672**: 640 confirmed, and **32 more unresolved**, because they are spelled like a constant in Mathlib's or Lean's name list and a spelling does not identify a constant. If the type itself must be `Fact _`, it is **between 30 and 40**: 30 confirmed, 10 of the 32 unresolved. Under no reading in the table below can it be 54. The 640 confirmed are 534 compiler-made `_proof_N` constants and 106 others. (Headline, table and roster headings corrected on 3 December after Codex's review C22; how the 32 arose is in the last section.)

**NOT HELD means that our pre-registered prediction failed, not that Adriazola's 54 is refuted:** our count is of declarations in the export whose type has head `Fact` (type level), the 54 is a source-level count of `instance : Fact _` declarations, and the two count different things.

The claim (Adriazola, docs/EXTERNAL_THEOREMS.md) counts `instance : Fact _` declarations. The export keeps no instance attribute, so this count is by type, as the pre-registration says; it counts every constant of type `Fact _`, which includes ones that are not declared as instances and compiler-made lemmas. I do not know how the reconstruction counted, and I have not tried to make our number agree with it. It is not an audit of whether each hides an input from a statement; the descriptive columns below do not test that either.

## The Fact constants under each reading

"Confirmed": spelled like nothing in Mathlib's or Lean's name list. "With the unresolved": adding those of the 32 that fit the row.

| Reading of the rule | Confirmed | With the unresolved |
|---|---|---|
| Type's head constant is `Fact` after any leading binders (forall) are peeled (the reading used for the run; conditional instances included) | **640** | **640 to 672** |
| The same, but the type itself is `Fact _` (no leading binders) | 30 | 30 to 40 |
| First reading, leaving out compiler-made `_proof_N` constants | 106 | 106 to 123 |
| First reading, last name part begins `inst` | 27 | 27 to 30 |
| All `Fact` constants in the export, listed spellings included | 672 | 672 |

The pre-registered rule says "head constant `Fact`" without saying whether leading binders are peeled; I read it the first way and report the second beside it. **Neither is 54.**

## Reached by riemannHypothesis, and the spine

- Reached: 640 of the 640 confirmed. Not reached: 0.
- Region size: 510 of the 640 have region 1 (nothing hangs only from them); the largest are:
  - `GlobalTheory.RankOneChart.instFactRhsWLim_development`: region 1,252, depth 8, `Formalism.L2.SG.Pf.WB.RhsWLim`
  - `Formalism.L2.SG.Pf.CarrierT.factCoefCapAll`: region 69, depth 14, `Formalism.L2.SG.Pf.CarrierT.CoefCapAll`
  - `GlobalTheory.KFinDenseCarrier.instFactKFinDense_development`: region 57, depth 14, `Formalism.L2.SG.Pf.CarrierXAll.KFinDense`
  - `Formalism.BasicNotions.Examples₂.instFactExamplePrime`: region 12, depth 25, `(Nat.Prime Formalism.BasicNotions.Examples₂.T0)`
  - `Formalism.L2.SG.OwnFacts.FD.factDsigHC`: region 11, depth 8, `Formalism.L2.SG.Pf.SzHypFD.DsigHC`
  - `Formalism.L2.SG.OwnFacts.factDecLow`: region 8, depth 8, `Formalism.FourierDecayAlt.ThreeDimData.DecLow`
  - `Reformulated.AutPerF.IsUnitBall.instFactNotIsUnitSubtypeMemValuationSubringCast`: region 2, depth 4, `(Not (IsUnit (Subtype #5 (fun #5, (Membership.mem #6 (Valuat...`
  - `Formalism.MainNotions.flipOneThree.InstM.fact`: region 2, depth 28, `(Nat.Prime (Formalism.MainNotions.flipOneThree.InstM.p #0))`

## The 30 confirmed with no leading binders, in full (30 to 40: 10 more are unresolved by spelling)

| Constant | Has leading binders | Proposition (shortened) | Head of the proving term | Spine region |
|---|---|---|---|---|
| `Formalism.MainNotions.ColumnSystems.Pf.fact5` | no | `(Nat.Prime (OfNat.ofNat Nat 5 (instOfNatNat 5)))` | Fact.mk | 1 |
| `Formalism.L2.SG.OwnFacts.factCoefWeightedLoc` | no | `Formalism.L2.SG.SplitPrimeNormLemmas.CoefWeightedLoc` | Fact.mk | 1 |
| `ReciprocityTheory.ChartRestriction.G.I2.instMeasureSpaceUnitAddCircle_reciprocityTheory._proof_1` | no | `(LT.lt Real (Preorder.toLT Real (PartialOrder.toPreorder Real Real.partialOrder)...` | ZeroLEOneClass.factZeroLtOne | 1 |
| `ReciprocityTheory.L2DbarEstimates.Y.instMeasureSpaceUnitAddCircle_reciprocityTheory._proof_1` | no | `(LT.lt Real (Preorder.toLT Real (PartialOrder.toPreorder Real Real.partialOrder)...` | ZeroLEOneClass.factZeroLtOne | 1 |
| `ReciprocityTheory.ChartRestriction.G.I2.DimB.instMeasureSpaceUnitAddCircle_reciprocityTheory._proof_1` | no | `(LT.lt Real (Preorder.toLT Real (PartialOrder.toPreorder Real Real.partialOrder)...` | ZeroLEOneClass.factZeroLtOne | 1 |
| `GlobalTheory.instMeasureSpaceUnitAddCircle_development._proof_1` | no | `(LT.lt Real (Preorder.toLT Real (PartialOrder.toPreorder Real Real.partialOrder)...` | ZeroLEOneClass.factZeroLtOne | 1 |
| `Formalism.fact_prime_seven` | no | `(Nat.Prime (OfNat.ofNat Nat 7 (instOfNatNat 7)))` | Fact.mk | 1 |
| `Formalism.BasicNotions.Examples₂.instFactExamplePrime` | no | `(Nat.Prime Formalism.BasicNotions.Examples₂.T0)` | Fact.mk | 12 |
| `Formalism.L2.SG.OwnFacts.factDecLow` | no | `Formalism.FourierDecayAlt.ThreeDimData.DecLow` | Fact.mk | 8 |
| `Formalism.L2.SG.OwnFacts.factBesselNVGap` | no | `Formalism.L2.SG.SplitPrimeNormLemmas.BesselNVGap` | Fact.mk | 1 |
| `Formalism.L2.SG.OwnFacts.factMultOne` | no | `Formalism.MainNotions.DiscreteSeriesWeylDimension.LowKMultOneG` | Fact.mk | 1 |
| `Formalism.L2.SG.OwnFacts.factExists` | no | `Formalism.MainNotions.DiscreteSeriesWeylDimension.DiscreteSeriesExistsG` | Fact.mk | 1 |
| `Formalism.L2.SG.OwnFacts.FD.factDsigHC` | no | `Formalism.L2.SG.Pf.SzHypFD.DsigHC` | Fact.mk | 11 |
| `GlobalTheory.UnitaryVolume.factTwoPi` | no | `(LT.lt Real Real.instLT (OfNat.ofNat Real 0 (Zero.toOfNat0 Real Real.instZero)) ...` | Fact.mk | 1 |
| `GlobalTheory.CircleArc.factTwoPiPos` | no | `(LT.lt Real Real.instLT (OfNat.ofNat Real 0 (Zero.toOfNat0 Real Real.instZero)) ...` | Fact.mk | 1 |
| `PI.ExistsGaugeMeasureForEachRank.W.fact_two_pi` | no | `(LT.lt Real Real.instLT (OfNat.ofNat Real 0 (Zero.toOfNat0 Real Real.instZero)) ...` | Fact.mk | 1 |
| `GlobalTheory.GaugeVolumeUD.instFactGaugeVolUD_development` | no | `PI.AprimeInfW.GaugeVolUD` | Fact.mk | 2 |
| `GlobalTheory.RankOneChart.instFactRhsWLim_development` | no | `Formalism.L2.SG.Pf.WB.RhsWLim` | Fact.mk | 1,252 |
| `GlobalTheory.instFactHermRepUnram_development` | no | `Formalism.HermitianLattices.Ext.L3.HermRepUnram` | Fact.mk | 1 |
| `Formalism.L2.SG.OwnFacts.factBesselNVG` | no | `Formalism.L2.SG.LitS.PfNVG.BesselNVG` | Fact.mk | 1 |
| `Formalism.L2.SG.OwnFacts.factHighestWeight` | no | `Formalism.MainNotions.DiscreteSeriesWeylDimension.HighestWeightExists` | Fact.mk | 1 |
| `GlobalTheory.KFinDenseCarrier.instFactKFinDense_development` | no | `Formalism.L2.SG.Pf.CarrierXAll.KFinDense` | Fact.mk | 57 |
| `Formalism.L2.SG.OwnFacts.factGaugeVol` | no | `PI.AprimeInfW.GaugeVolUD` | Fact.mk | 1 |
| `Formalism.L2.SG.Pf.CarrierT.factCoefCapAll` | no | `Formalism.L2.SG.Pf.CarrierT.CoefCapAll` | Fact.mk | 69 |
| `GroundTheory.ProfCoh.reprIco._proof_1` | no | `(LT.lt Rat (Preorder.toLT Rat (PartialOrder.toPreorder Rat Rat.instPartialOrder)...` | ZeroLEOneClass.factZeroLtOne | 1 |
| `GroundTheory.Heights₂.Heights.TorsionEquidistribution.Statement._proof_1` | no | `(LT.lt Real (Preorder.toLT Real (PartialOrder.toPreorder Real Real.partialOrder)...` | ZeroLEOneClass.factZeroLtOne | 1 |
| `UpperTheory.V.Z.Bc.factTwo` | no | `(Eq Nat (OfNat.ofNat Nat 2 (instOfNatNat 2)) (OfNat.ofNat Nat 2 (instOfNatNat 2)...` | Fact.mk | 1 |
| `UpperTheory.Gal.Gen.LocOp._proof_1` | no | `(LT.lt Real (Preorder.toLT Real (PartialOrder.toPreorder Real Real.partialOrder)...` | ZeroLEOneClass.factZeroLtOne | 1 |
| `UpperTheory.Gal.Gen.MeanVal._proof_1` | no | `(LT.lt Real (Preorder.toLT Real (PartialOrder.toPreorder Real Real.partialOrder)...` | ZeroLEOneClass.factZeroLtOne | 1 |
| `UpperTheory.Gal.Gen.InjAE._proof_1` | no | `(LT.lt Real (Preorder.toLT Real (PartialOrder.toPreorder Real Real.partialOrder)...` | ZeroLEOneClass.factZeroLtOne | 1 |

## The 106 confirmed that are not compiler-made `_proof_N` constants, in full (106 to 123 with the unresolved)

| Constant | Has leading binders | Proposition (shortened) | Head of the proving term | Spine region |
|---|---|---|---|---|
| `Formalism.BasicNotions.Examples₂.NZ.fact_g` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g #2 #1 #0))` | Fact.mk | 1 |
| `Formalism.BasicNotions.Examples₂.instFactExamplePrime` | no | `(Nat.Prime Formalism.BasicNotions.Examples₂.T0)` | Fact.mk | 12 |
| `Formalism.BasicNotions.JetLoc.hl` | yes | `(Nat.Prime (Formalism.BasicNotions.JetLoc.l #0))` | (a proj) | 1 |
| `Formalism.BasicNotions.JetLoc1.hl` | yes | `(Nat.Prime (Formalism.BasicNotions.JetLoc1.l #0))` | (a proj) | 1 |
| `Formalism.BasicNotions.Loc.factOC` | yes | `(Not (IsUnit (Subtype (PadicComplex #1 #0) (fun (PadicComplex #1 #0), (Membershi...` | Fact.mk | 1 |
| `Formalism.BasicNotions.NData.lPrime` | yes | `(Nat.Prime (Formalism.BasicNotions.NData.l #4 #3 #2 #1 #0))` | (a proj) | 1 |
| `Formalism.BasicNotions.NTw.lPrime` | yes | `(Nat.Prime (Formalism.BasicNotions.NTw.l #8 #7 #6 #5 #4 #3 #2 #1 #0))` | (a proj) | 1 |
| `Formalism.BasicNotions.factResChar` | yes | `(Nat.Prime (Formalism.BasicNotions.Rows.Places.resChar (Formalism.BasicNotions.R...` | Fact.mk | 1 |
| `Formalism.L2.Fam.NPC.BaseC.factRes` | yes | `(Nat.Prime (Formalism.BasicNotions.Rows.Places.resChar (Formalism.BasicNotions.R...` | Fact.mk | 1 |
| `Formalism.L2.FormalSeriesBounds.ValuationFitting.factL` | yes | `(Nat.Prime (Formalism.L2.FormalSeriesBounds.VF.l #2 #1 #0))` | Fact.mk | 1 |
| `Formalism.L2.GlobalTheoryTheory.ConcNWeight.factG` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.br_factPrime` | yes | `(Nat.Prime (Formalism.HC.HostRaw.d (Formalism.BasicNotions.Ranks.toFrame (Formal...` | Fact.mk | 1 |
| `Formalism.L2.SG.AllRowsOf.factG'` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `Formalism.L2.SG.AllRowsOf.factG''` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `Formalism.L2.SG.OwnFacts.FD.factDsigHC` | no | `Formalism.L2.SG.Pf.SzHypFD.DsigHC` | Fact.mk | 11 |
| `Formalism.L2.SG.OwnFacts.factBesselNVG` | no | `Formalism.L2.SG.LitS.PfNVG.BesselNVG` | Fact.mk | 1 |
| `Formalism.L2.SG.OwnFacts.factBesselNVGap` | no | `Formalism.L2.SG.SplitPrimeNormLemmas.BesselNVGap` | Fact.mk | 1 |
| `Formalism.L2.SG.OwnFacts.factCoefWeightedLoc` | no | `Formalism.L2.SG.SplitPrimeNormLemmas.CoefWeightedLoc` | Fact.mk | 1 |
| `Formalism.L2.SG.OwnFacts.factDecLow` | no | `Formalism.FourierDecayAlt.ThreeDimData.DecLow` | Fact.mk | 8 |
| `Formalism.L2.SG.OwnFacts.factExists` | no | `Formalism.MainNotions.DiscreteSeriesWeylDimension.DiscreteSeriesExistsG` | Fact.mk | 1 |
| `Formalism.L2.SG.OwnFacts.factGaugeVol` | no | `PI.AprimeInfW.GaugeVolUD` | Fact.mk | 1 |
| `Formalism.L2.SG.OwnFacts.factHighestWeight` | no | `Formalism.MainNotions.DiscreteSeriesWeylDimension.HighestWeightExists` | Fact.mk | 1 |
| `Formalism.L2.SG.OwnFacts.factMultOne` | no | `Formalism.MainNotions.DiscreteSeriesWeylDimension.LowKMultOneG` | Fact.mk | 1 |
| `Formalism.L2.SG.Pf.AllRowsAdd.instFactG'` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `Formalism.L2.SG.Pf.AllRowsEtOne.instFactG` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `Formalism.L2.SG.Pf.CarrierT.factCoefCapAll` | no | `Formalism.L2.SG.Pf.CarrierT.CoefCapAll` | Fact.mk | 69 |
| `Formalism.L2.SG.Pf.LocCP.factRes` | yes | `(Nat.Prime (Formalism.MainNotions.S.Loc.resChar #3 #2 #1 #0))` | Fact.mk | 1 |
| `Formalism.MainNotions.ColumnSystems.Pf.fact5` | no | `(Nat.Prime (OfNat.ofNat Nat 5 (instOfNatNat 5)))` | Fact.mk | 1 |
| `Formalism.MainNotions.LiftErrorLocal.instFactG` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `Formalism.MainNotions.N.Ln03.factP` | yes | `(Nat.Prime (Formalism.WeaklyAdmissibleFiltrations.PeriodData.p #25 #24 #23 #22 #...` | Fact.mk | 1 |
| `Formalism.MainNotions.N.PlaceLabelTeichmuller.factG` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `Formalism.MainNotions.N.PlaceLabelTeichmuller.factG'` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `Formalism.MainNotions.OrbitPlaces.instFactRes` | yes | `(Nat.Prime (Formalism.BasicNotions.Rows.Places.resChar (Formalism.BasicNotions.R...` | Fact.mk | 1 |
| `Formalism.MainNotions.PrimeDegreeVariant.factG` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `Formalism.MainNotions.S.Loc.LocAt.ellPrime` | yes | `(Nat.Prime (Formalism.MainNotions.S.Loc.resChar #9 #7 #6 #1))` | (a proj) | 1 |
| `Formalism.MainNotions.flipOneThree.Inst.fact` | yes | `(Nat.Prime (Formalism.MainNotions.flipOneThree.Inst.p #0))` | Fact.mk | 1 |
| `Formalism.MainNotions.flipOneThree.InstM.fact` | yes | `(Nat.Prime (Formalism.MainNotions.flipOneThree.InstM.p #0))` | Fact.mk | 2 |
| `Formalism.Per.instFactNotIsUnitOCCast` | yes | `(Not (IsUnit (Formalism.Per.OC #1 #0) (Semiring.toMonoid (Formalism.Per.OC #1 #0...` | inferInstance | 1 |
| `Formalism.Per6.factNotUnit` | yes | `(Not (IsUnit (Subtype (PadicComplex #1 #0) (fun (PadicComplex #1 #0), (Membershi...` | Fact.mk | 2 |
| `Formalism.fact_prime_seven` | no | `(Nat.Prime (OfNat.ofNat Nat 7 (instOfNatNat 7)))` | Fact.mk | 1 |
| `GlobalTheory.AdeleSplitP.instFactPrimeValNat_development` | yes | `(Nat.Prime (Subtype.val Nat (fun Nat, (Nat.Prime #0)) #0))` | Fact.mk | 1 |
| `GlobalTheory.AdeleZ.instFactPrimeValNat_development` | yes | `(Nat.Prime (Subtype.val Nat (fun Nat, (Nat.Prime #0)) #0))` | Fact.mk | 1 |
| `GlobalTheory.BadCount.factG` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `GlobalTheory.CharDepth.ValExt.nonunit` | yes | `(Not (IsUnit (GlobalTheory.CharDepth.ValExt.O #3 #2 #1 #0) (Semiring.toMonoid (G...` | (a proj) | 1 |
| `GlobalTheory.CircleArc.factTwoPiPos` | no | `(LT.lt Real Real.instLT (OfNat.ofNat Real 0 (Zero.toOfNat0 Real Real.instZero)) ...` | Fact.mk | 1 |
| `GlobalTheory.CompHt.factPadic` | yes | `(Not (IsUnit (Subtype (PadicComplex #1 #0) (fun (PadicComplex #1 #0), (Membershi...` | Fact.mk | 1 |
| `GlobalTheory.CompanionTheory.Ar.Fl.factPrimes` | yes | `(Nat.Prime (Subtype.val Nat (fun Nat, (Nat.Prime #0)) #0))` | Fact.mk | 1 |
| `GlobalTheory.CovTop.LocShareNum.factG` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `GlobalTheory.DefFree.factTypePrime` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `GlobalTheory.GaugeVolumeUD.instFactGaugeVolUD_development` | no | `PI.AprimeInfW.GaugeVolUD` | Fact.mk | 2 |
| `GlobalTheory.GaussExt.instFactIrreduciblePolynomialHAddHPowXOfNat_development` | yes | `(Irreducible (Polynomial #3 (DivisionSemiring.toSemiring #3 (Semifield.toDivisio...` | Fact.mk | 2 |
| `GlobalTheory.GoodTypes.factPrime` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `GlobalTheory.HeightCounting.LocNd.lPrime` | yes | `(Nat.Prime (GlobalTheory.HeightCounting.LocNd.l #8 #7 #6 #5 #4 #3 #2 #1 #0))` | (a proj) | 1 |
| `GlobalTheory.HeightCounting.TwR.lPrime` | yes | `(Nat.Prime (GlobalTheory.HeightCounting.TwR.l #8 #7 #6 #5 #4 #3 #2 #1 #0))` | (a proj) | 1 |
| `GlobalTheory.HeightCounting.factRes` | yes | `(Nat.Prime (Formalism.BasicNotions.Rows.Places.resChar (Formalism.BasicNotions.R...` | Fact.mk | 1 |
| `GlobalTheory.IndefiniteRowSideFullHecke.LevelCuspCharacters.factPrime` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g #2 #1 #0))` | Fact.mk | 1 |
| `GlobalTheory.IndefiniteRowSideFullHecke.PlusPolynomialRoots.instFactIrreduciblePolynomialValAndMonicEqNatNatDegreeNeEvalOfNatSharp` | yes | `(Irreducible (Polynomial #6 (DivisionSemiring.toSemiring #6 (Semifield.toDivisio...` | Fact.mk | 1 |
| `GlobalTheory.IndefiniteRowSideFullHecke.SelfReciprocalLocalField.instFactIrreduciblePolynomialValIsSelfRecip` | yes | `(Irreducible (Polynomial #5 (DivisionSemiring.toSemiring #5 (Semifield.toDivisio...` | Fact.mk | 1 |
| `GlobalTheory.KFinDenseCarrier.instFactKFinDense_development` | no | `Formalism.L2.SG.Pf.CarrierXAll.KFinDense` | Fact.mk | 57 |
| `GlobalTheory.Mem.Col2.resCh_prime` | yes | `(Nat.Prime (GlobalTheory.Mem.Col2.resCh #3 #2 #1 #0))` | Fact.mk | 1 |
| `GlobalTheory.Mem.Top.factType` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g #2 #1 #0))` | Fact.mk | 1 |
| `GlobalTheory.NormLevelCompare.instFactPrimeValNat_development` | yes | `(Nat.Prime (Subtype.val Nat (fun Nat, (Nat.Prime #0)) #0))` | Fact.mk | 1 |
| `GlobalTheory.PassOp.factGk` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `GlobalTheory.PassOp.instFactPrimeGHost_development` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `GlobalTheory.RankOneChart.instFactRhsWLim_development` | no | `Formalism.L2.SG.Pf.WB.RhsWLim` | Fact.mk | 1,252 |
| `GlobalTheory.RowLev.factTypePrime` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `GlobalTheory.SerSys.Bridge.factT` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `GlobalTheory.SerSys.factTypePrime` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `GlobalTheory.SerSys.instFactPrimeGHost_development` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `GlobalTheory.TwInputs.Move.RestN.lPrime` | yes | `(Nat.Prime (GlobalTheory.TwInputs.Move.RestN.l #6 #5 #4 #3 #2 #1 #0))` | (a proj) | 1 |
| `GlobalTheory.TypeRec.factG` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `GlobalTheory.TypeRec.instFactPrimeGHost_development` | yes | `(Nat.Prime (Formalism.BasicNotions.Host.g (Formalism.BasicNotions.D7.R #1) (Form...` | Fact.mk | 1 |
| `GlobalTheory.UnitaryVolume.factTwoPi` | no | `(LT.lt Real Real.instLT (OfNat.ofNat Real 0 (Zero.toOfNat0 Real Real.instZero)) ...` | Fact.mk | 1 |
| `GlobalTheory.instFactHermRepUnram_development` | no | `Formalism.HermitianLattices.Ext.L3.HermRepUnram` | Fact.mk | 1 |
| `GroundTheory.Automorphic.AdelicGLn.factIsOpenIntegralGL` | yes | `(forall (IsDedekindDomain.HeightOneSpectrum (NumberField.RingOfIntegers #3 #2) (...` | Fact.mk | 1 |
| `GroundTheory.Automorphic.GJStandardL.fact_isOpen_integralGL` | yes | `(forall (IsDedekindDomain.HeightOneSpectrum (NumberField.RingOfIntegers #3 #2) (...` | Fact.mk | 1 |
| `GroundTheory.Automorphic.GJStandardL.fact_isOpen_integralMatrices` | yes | `(forall (IsDedekindDomain.HeightOneSpectrum (NumberField.RingOfIntegers #3 #2) (...` | Fact.mk | 1 |
| `GroundTheory.Global.Cyclotomic.factPrime` | yes | `(Nat.Prime (Subtype.val Nat (fun Nat, (Nat.Prime #0)) #0))` | Fact.mk | 1 |
| `GroundTheory.Global.CyclotomicSymbol.fact_le_compositum_left` | yes | `(LE.le GroundTheory.Global.FiniteSubfield (Subtype.instLE (IntermediateField Rat...` | Fact.mk | 1 |
| `GroundTheory.Global.CyclotomicSymbol.fact_le_compositum_right` | yes | `(LE.le GroundTheory.Global.FiniteSubfield (Subtype.instLE (IntermediateField Rat...` | Fact.mk | 1 |
| `GroundTheory.Global.IdeleClassLimit.fact_fixedSubfield_le` | yes | `(LE.le GroundTheory.Global.FiniteSubfield (Subtype.instLE (IntermediateField Rat...` | Fact.mk | 2 |
| `GroundTheory.Global.IdeleClassLimit.fact_le_fixedSubfield` | yes | `(LE.le GroundTheory.Global.FiniteSubfield (Subtype.instLE (IntermediateField Rat...` | Fact.mk | 1 |
| `GroundTheory.Global.RationalSymbol.instFactPrimePrime` | yes | `(Nat.Prime (GroundTheory.Global.RationalSymbol.prime #0))` | Fact.mk | 1 |
| `GroundTheory.Global.fact_baseField_le` | yes | `(LE.le GroundTheory.Global.FiniteSubfield (Subtype.instLE (IntermediateField Rat...` | Fact.mk | 1 |
| `GroundTheory.Global.fact_isOpen_adicCompletionIntegers` | yes | `(forall (IsDedekindDomain.HeightOneSpectrum (NumberField.RingOfIntegers #2 #1) (...` | Fact.mk | 1 |
| `GroundTheory.Global.instFactPrimeValNat_groundTheory` | yes | `(Nat.Prime (Subtype.val Nat (fun Nat, (Nat.Prime #0)) #0))` | Fact.mk | 1 |
| `GroundTheory.LocalField.CharZero.fact_prime_ringChar` | yes | `(Nat.Prime (ringChar (IsLocalRing.ResidueField (Subtype #4 (fun #4, (Membership....` | Fact.mk | 1 |
| `GroundTheory.PAdicHodge.IsPerfectoidField.fact_not_isUnit` | yes | `(Not (IsUnit (Subtype #5 (fun #5, (Membership.mem #6 (Subring #6 (NonAssocCommRi...` | Fact.mk | 1 |
| `GroundTheory.PAdicHodge.IsPerfectoidField.fact_valuation_ne_one` | yes | `(Ne NNReal (DFunLike.coe (Valuation #5 NNReal (LinearOrderedCommGroupWithZero.to...` | Fact.mk | 1 |
| `GroundTheory.ProfCoh.GLevel.instFactLeFiniteSubfieldValAndNormalAlgEquivRatAlgebraicClosureFixingSubgroupIntermediateFieldFiniteDimensionalSubtypeMem` | yes | `(LE.le GroundTheory.Global.FiniteSubfield (Subtype.instLE (IntermediateField Rat...` | Fact.mk | 1 |
| `GroundTheory.ProfCoh.PicInf.fact_le_levelOfField` | yes | `(LE.le GroundTheory.Global.FiniteSubfield (Subtype.instLE (IntermediateField Rat...` | Fact.mk | 1 |
| `GroundTheory.ProfCoh.PicInf.fact_le_levelWith` | yes | `(LE.le GroundTheory.Global.FiniteSubfield (Subtype.instLE (IntermediateField Rat...` | Fact.mk | 1 |
| `GroundTheory.ProfCoh.fact_le_joinField` | yes | `(LE.le GroundTheory.Global.FiniteSubfield (Subtype.instLE (IntermediateField Rat...` | Fact.mk | 1 |
| `GroundTheory.ProfCoh.fact_le_levelOf` | yes | `(LE.le GroundTheory.Global.FiniteSubfield (Subtype.instLE (IntermediateField Rat...` | Fact.mk | 1 |
| `PI.ArtSch.factOC` | yes | `(Not (IsUnit (Subtype (PadicComplex #1 #0) (fun (PadicComplex #1 #0), (Membershi...` | Fact.mk | 1 |
| `PI.EntAtD.instFactRes` | yes | `(Nat.Prime (Formalism.BasicNotions.Rows.Places.resChar (Formalism.BasicNotions.R...` | Fact.mk | 1 |
| `PI.ExistsGaugeMeasureForEachRank.W.fact_two_pi` | no | `(LT.lt Real Real.instLT (OfNat.ofNat Real 0 (Zero.toOfNat0 Real Real.instZero)) ...` | Fact.mk | 1 |
| `PI.OrbJet.instFactRes` | yes | `(Nat.Prime (Formalism.BasicNotions.Rows.Places.resChar (Formalism.BasicNotions.R...` | Fact.mk | 1 |
| `PositivityTheory.Rg.BcB.G3.StructP.factIrr` | yes | `(Irreducible (Polynomial #3 (DivisionSemiring.toSemiring #3 (Semifield.toDivisio...` | Fact.mk | 1 |
| `Reformulated.AutPerF.IsUnitBall.instFactNotIsUnitSubtypeMemValuationSubringCast` | yes | `(Not (IsUnit (Subtype #5 (fun #5, (Membership.mem #6 (ValuationSubring #6 (Norme...` | Fact.mk | 2 |
| `Reformulated.AutPerF.instFactLtRealNormPadicComplexCastOfNat_development` | yes | `(LT.lt Real Real.instLT (Norm.norm (PadicComplex #1 #0) (UniformSpace.Completion...` | Fact.mk | 1 |
| `UpperTheory.Gal.Int.Geo.Plan.hp` | yes | `(Nat.Prime (UpperTheory.Gal.Int.Geo.Plan.p #10 #9 #8 #7 #6 #5 #4 #3 #2 #1 #0))` | (a proj) | 1 |
| `UpperTheory.V.HV.factPrimes` | yes | `(Nat.Prime (Subtype.val Nat (fun Nat, (Nat.Prime #0)) #0))` | Fact.mk | 1 |
| `UpperTheory.V.Z.Bc.factTwo` | no | `(Eq Nat (OfNat.ofNat Nat 2 (instOfNatNat 2)) (OfNat.ofNat Nat 2 (instOfNatNat 2)...` | Fact.mk | 1 |
| `_private.Development.AutomorphicArithmetic.AutomorphicVarieties.ModularityArgument.ThresholdArguments.DenseThresholdCases.TCoreEig.0.eig_pt` | yes | `(forall (AlgHom (Subtype (PadicAlgCl #8 #7) (fun (PadicAlgCl #8 #7), (Membership...` | Fact.mk | 2 |
| `instFactPrimeValNat_development` | yes | `(Nat.Prime (Subtype.val Nat (fun Nat, (Nat.Prime #0)) #0))` | Fact.mk | 1 |

## The 534 compiler-made `_proof_N` constants, summarised

Lean abstracts a proof of a `Prop` out of a term as an auxiliary lemma named `_proof_N`; a `Fact _` instance inside a definition is such a term. They are listed in `D:/fact-audit/l2.json`, not here. By head of the proving term:

- `GroundTheory.PAdicHodge.IsPerfectoidField.fact_not_isUnit`: 116
- `Formalism.BasicNotions.NData.lPrime`: 111
- `Fact.mk`: 67
- `Formalism.MainNotions.LiftErrorLocal.instFactG`: 60
- `Formalism.BasicNotions.Fb._proof_1`: 44
- `Formalism.BasicNotions.NTw.lPrime`: 37
- `ZeroLEOneClass.factZeroLtOne`: 9
- `(a lam)`: 8
- `GlobalTheory.Mem.Top.factType`: 7
- `GlobalTheory.DefFree.factTypePrime`: 7

## By the first name part

- `GlobalTheory`: 315
- `Formalism`: 141
- `GroundTheory`: 58
- `CrystallineSemistableComparison`: 50
- `UpperTheory`: 37
- `_private`: 11
- `PI`: 8
- `PositivityTheory`: 5
- `ReciprocityTheory`: 4
- `Cmp6`: 4
- `Reformulated`: 2
- `period_ring_base`: 2
- `LogUniqueAlt`: 1
- `DeRhamPotentiallySemistable`: 1
- `instFactPrimeValNat_development`: 1

## After Codex's batch 7 fixes (2 December 2026)

Review C15 found that constants were joined with the name list and the spine tree by their printed spelling, which does not identify a constant (the list writes `A.«b.c»` and `A.b.c` alike). Reproduced on a made-up export (`tests/check_fact_audit.py`) and fixed: a constant spelled like a listed one is now reported apart as **unresolved**, and a spine region is given only for a spelling that is unique in the export and in the tree. The list holds spellings only, so for this run none of the 32 excluded constants can be confirmed to be the listed one. Rerun on the same inputs:

| | Before | After |
|---|---|---|
| `Fact` constants in the export | 672 | 672 |
| Not in the name list | 640 | 640 (now a lower bound) |
| Excluded because the spelling is listed | 32, excluded | 32, **unresolved**: the count is between 640 and 672 |
| No leading binders, not in the list | 30 | 30 (with up to 10 more among the unresolved: 30 to 40) |
| Reached by `riemannHypothesis` (of those not in the list) | 640 | 640, no region unresolved |

The 640 rows are the same, with the same propositions and regions. **The pre-registered verdict reads the same:** neither 640 to 672 nor 30 to 40 is 54. Resolving the 32 would need a name list that records the parts of each name (a change to `tools/lean/ModuleOf.lean` and a new run over a compiled Mathlib); not done. The unresolved names are in `D:/fact-audit/batch7/l2.json`. Receipt: `results/fact-audit-batch7.receipt.json`.

The `tools/literature_bundles.py` copy on this branch is the fixed one, identical to the one on `literature-bundles`.
