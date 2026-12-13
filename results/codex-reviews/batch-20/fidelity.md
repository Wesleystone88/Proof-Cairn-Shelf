# Batch 20 C39: statement fidelity — untested

Scope and revision: see standing_invitation.md. This reviews-20 run reconfirms the same frozen candidate; proposed parallel fixes are not present in it. This is a direct reading comparison of 18 statement fragments, including every one of the 16 trunk nodes. Source paths below are relative to snapshot-dec15/sources/. The data is after/samples/proof-microscope/data/rh-main-chain.json:1 (the complete JSON is on one line); each row identifies its node by name. CAPTIONS.md supplies the same displayed fragments and source URLs.

## Source comparison

In each row the displayed fragment agrees with the supplied source from the declaration keyword through :=, or through where for the instance. The following proof body is deliberately omitted. This agrees with DATA-CONTRACT.md:53; it is not a comparison of complete declarations or elaborated Lean types. Private names in the index have a _private prefix; their source declaration has the private keyword and the unwrapped name.

| Walk step / node | Source file and lines | Reading finding |
|---|---|---|
| 1 riemannHypothesis | grh/src/Main.lean:5 | Same header; New.zeta_zeros_on_line New.grh is the omitted proof. |
| 2 New.grh | grh/src/New/Reduction/OneSidedBound.lean:239 | Same header through :=. |
| 3 New.eventually_primeRemainder_le_rpow | grh/src/New/Reduction/OneSidedBound.lean:200–202 | Same binders, divisibility, congruence, epsilon and eventual real bound. |
| 4 New.eventually_primeRemainder_natCast_le | grh/src/New/Reduction/OneSidedBound.lean:125–128 | Same epsilon hypotheses, natural-number quantifier, constant and exponent. |
| 5 New.Data.primeRemainder_le | grh/src/New/Reduction/OneSidedBound.lean:33–35 | Same three terms and absolute values. |
| 6 New.star_inequality | grh/src/New/Reduction/MainInequality.lean:87–88 | Same D.m, totalRemainder and logB power. |
| 7 New.Data.integral_forms_long | grh/src/New/Determinant/Twist/LongForms.lean:214–217 | Same independence, rank, IndexLe, CovolumeLe and conclusion. Earlier D context is not copied. |
| 8 New.Data.exists_hasSmallRatios_heightLe_liftDeterminant_div | grh/src/New/Determinant/Twist/LongForms.lean:139–142 | Same existential family, range of j, height expression and determinant ratio. |
| 9 New.exists_isRegularFamily | grh/src/New/Congruences/FitTwistsExist.lean:517–518 | Same existential family and predicate. |
| 10 New.Selmer.exists_mFoldTwist_hasDenominatorsLe | grh/src/New/Congruences/FitTwistsExist.lean:475–481 | Same coprimality, ramified-pair ratio and denominator budget. |
| 11 New.GaloisRep.sphericalCompat_of_odd | grh/src/Lib/GaloisRep/Main/OddRank.lean:418–421 | Same field/prime classes, odd rank and SphericalCompat conclusion. |
| 12 New.GaloisRep.sphericalCompat_of_split | grh/src/Lib/GaloisRep/Main/SplitCase.lean:567–572 | Same split-prime hypothesis and conclusion. |
| 13 private New.GaloisRep.exists_rep_of_free_weight | grh/src/Lib/GaloisRep/Main/SplitCase.lean:463–482 | Same place and weight hypotheses, characteristic polynomial equality and conditional local conclusion. |
| 14 New.GaloisRep.exists_rep_of_cuspidal_type | grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean:822–845 | Same cuspidal and free-jumps hypotheses, filter equality and local implication; source comments retained. |
| 15 private New.GaloisRep.exists_padicRep_of_cuspidal_type_at_embedding | grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean:682–702 | Same embedding/place hypotheses, joined filter and OccursIn conclusion. |
| 16 private New.GaloisRep.exists_padicRep_of_pel | grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean:514–527 | Same PEL hypotheses, J occurrence requirement and conclusion at safe places. |
| Side: New.GaloisRep.exists_galRep_charpoly_eq_of_forall_embedding | grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean:317–332 | Header includes hF and the scoped h_one premise. The copied Lean is faithful; its plain-language limitation is M1. |
| Side: CategoryTheory.IsGrothendieckAbelian.enoughInjectives | mathlib/EnoughInjectives.lean:380 | Same instance header through where. The source URL names Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679, not Sernau; issue metadata is M2. |

**NOTE:** No miscopied header was identified in this reading sample. This does not certify all 46 copied headers, the 93 export receipts, implicit parameters, definitions behind predicates, or the proof. Sources are the frozen local copies; no remote download, Git provenance check, Lean elaboration or kernel check was performed. The result report's P4 28-of-28 statement remains its author's reported check, not this review's runtime result.

**SHOULD — rh.html:18,46 and microscope.js:207.** Describe the panel as a source header fragment and explain that proof bodies and earlier variables are omitted. The local-variable warning is valuable and should remain. “Statement” alone can suggest a complete self-contained proposition even when the header contains D or C from earlier context.


