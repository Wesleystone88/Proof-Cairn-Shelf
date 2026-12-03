# Epstein's literature-bundle count, replicated on the original export

Run 2 December 2026 by Claude Code, after `results/literature-bundles-prereg.md` (committed and pushed first, `da68d46`; not edited). Counted with `tools/literature_bundles.py` (new, on this branch; no test beyond this run yet, so Codex's review is wanted) on our index of the original export (`D:\rh-index-pcs1`, fingerprint `5a4ed377f5628622…`). Full output: `D:\literature-bundles\l1.json` (sha256 `45a6f4b4a74c28425fa1404f70bad0a7005419e26b257b95716e86658b16eb76`).

## Result

| | Predicted (the claim) | Counted | |
|---|---|---|---|
| E1. Literature theorems | 195 | **176** | **NOT HELD** |
| E2. Of them, using a field of the bundle | 4 | **8** | **NOT HELD** |
| Mention the binder at all in their proof term (not predicted) | | 31 | |

The counting rule is the pre-registered one, and is not changed here. A difference that comes from the rule is a finding about the claim.

How 176 comes about: 181 theorems have a name whose last part ends in `_of_literature`; 176 of those have a binder whose type's head constant is `OpenLiteratureStatements` (all 176 have exactly one such binder). The five that do not are listed below. All 176 are in `UpperTheory.LiteratureTheorems`.

**Investigation (descriptive; none of this changes E1 or E2).**
- Counting by the binder alone, whatever the theorem is called, there are **198** theorems with an `OpenLiteratureStatements` binder: the 176 and 22 more, listed below. Three of the 22 are the structure's own field projections (`OpenLiteratureStatements.localLanglandsExists`, `.galoisRepOfPolarizedPairLit`, `.caraianiLocalGlobalDual`, taking the structure as their binder). 198 minus those three is **195**, the number in the claim. That is a coincidence of counts that suggests the claim's 195 was counted by the binder, not by the `_of_literature` ending (GUESS: I have not seen how the blueprint counted, and the blueprint's own text was not fetched). Another reading: names with `literature` anywhere in their last part give 194 theorems (181 + 13), which is not 195 either.
- On that wider set (195 theorems, the three projections left out) **13** use a field of the bundle (the eight below, plus `literature_local`, `literature_automorphy`, `literature_nonexistence`, `published_results_eigen`, `every_character_of_literature_of_vWin`). Not 4 either way. Run with `--any-name`; output `D:\literature-bundles\l1-any-name.json` (sha256 `8250b9620f8add21c9b32dc8093980bf7a70feac102fcfac126dc070c6fd6d0e`).
- Of the eight users under the pre-registered rule, **three** apply a field's projection function themselves in their own proof term (`local_langlands_recT_exists_of_literature`, `pair_u_of_literature`, `carU_local_global_of_literature`) and five reach their fields only through a helper declaration. Neither 3 nor 8 is 4. I have no account of where 4 comes from.
- What "uses" means in this count: a field is reached through the binder flowing into an argument of a declaration whose own value then projects it. No `proj` node sits in the own term of any of the eight (they go through the generated projection functions, which are themselves declarations).
- Method limits: the walk follows the binder only where it is itself an argument of a constant, a projection, or a let; anything else is logged as "escaped" in the JSON. No escape was recorded for any of the 176 (every `escaped` list in the JSON is empty), so the count is not short of a case the walk could not follow.

## What riemannHypothesis reaches (descriptive; saved tree `D:\rh-spine\spine-rh-tree.md`)

- All **176** literature theorems are reached by `riemannHypothesis`, and so are all eight users.
- Their spine depths run from 6 to 10.
- The largest spine region among them is `theta_integrals_agree_and_local_matching_of_literature`, region **14,173** declarations (0.97% of the 1,468,389 reached; depth 6). Next: `siegel_toroidal_integral_of_literature` 5,446, `siegel_weil_std_of_literature` 2,556, `arith_hilbert_samuel_of_literature` 2,377, `join_out_of_literature` 2,220.
- None of those five largest uses its bundle. (Outside the 176: `every_character_of_literature_of_vWin`, one of the 22, has a region of 849,480 (57.85%) at depth 5 and does reach three fields.)
- A region is the part of the proof that exists only to serve that declaration; its size is not a measure of how much mathematics it is.

## The users, by name (E2)

| Theorem | Fields reached | Own term applies the field's projection function itself |
|---|---|---|
| `local_langlands_recT_exists_of_literature` | `localLanglandsExists` | yes |
| `pair_u_of_literature` | `galoisRepOfPolarizedPairLit`, `localLanglandsExists` | yes |
| `cusp_u_of_literature` | `galoisRepOfPolarizedPairLit`, `localLanglandsExists` | no, through a helper declaration |
| `local_langlands_gl_recT_exists_of_literature` | `localLanglandsExists` | no, through a helper declaration |
| `hecke_l_adic_character_crystalline_of_literature` | `localLanglandsExists` | no, through a helper declaration |
| `hecke_l_adic_character_above_of_literature` | `localLanglandsExists` | no, through a helper declaration |
| `carU_local_global_of_literature` | `caraianiLocalGlobalDual` | yes |
| `carU_above_l_of_literature` | `caraianiLocalGlobalDual`, `localLanglandsExists` | no, through a helper declaration |

## Literature theorems that mention the bundle but reach no field (23)

`gelfand_kazhdan_dual_of_literature`, `base_change_definite_unitary_group_of_literature`, `bhatt_scholze_crystalline_lattices_of_literature`, `algebraic_character_wd_of_literature`, `zelevinsky_polynomial_ring_of_literature`, `depth_zero_induction_of_literature`, `unlinked_product_irreducible_of_literature`, `regular_algebraic_purity_of_literature`, `hecke_l_adic_parameter_above_of_literature`, `ray_character_artin_of_literature`, `flath_factorisation_of_literature`, `tempered_product_of_square_integrable_of_literature`, `square_integrable_segment_of_literature`, `greenberg_wiles_of_literature`, `siegel_klingen_deligne_ribet_of_literature`, `join_out_of_literature`, `rallis_inner_product_convergent_of_literature`, `theta_integrals_agree_and_local_matching_of_literature`, `arith_hilbert_samuel_of_literature`, `vol_ge_of_literature`, `vol_nef_of_literature`, `grothendieck_deformation_of_literature`, `grothendieck_messing_of_literature`

## Names ending `_of_literature` with no bundle binder (5)

- `Formalism.MainNotions.LiftingTheory.wach_first_clause_of_literature`
- `Formalism.MainNotions.LiftingTheory.wach_statement_of_literature`
- `Formalism.MainNotions.RamifiedCoefficientChains.S9.LocalLemmasFromLiterature.local_lemmas_of_literature`
- `Formalism.MainNotions.prop_two_six_congruence_family_of_literature`
- `GlobalTheory.T.strict_vanishing_dual_of_literature`

## Theorems with a bundle binder whose name does not end `_of_literature` (22)

- `OpenLiteratureStatements.localLanglandsExists` - reaches localLanglandsExists
- `OpenLiteratureStatements.galoisRepOfPolarizedPairLit` - reaches galoisRepOfPolarizedPairLit
- `base_change_isobaric`
- `doubling_method`
- `OpenLiteratureStatements.caraianiLocalGlobalDual` - reaches caraianiLocalGlobalDual
- `siegel_eisenstein_simple_pole`
- `literature_local` - reaches localLanglandsExists
- `literature_automorphy` - reaches caraianiLocalGlobalDual, galoisRepOfPolarizedPairLit, localLanglandsExists
- `localEulerChar_alt_alt`
- `literature_cohomology`
- `ellipticMainTheoremCM'`
- `hilbertClassFieldJ'`
- `heckeTateFunctionalEquation'`
- `literature_nonexistence` - reaches caraianiLocalGlobalDual, galoisRepOfPolarizedPairLit, localLanglandsExists
- `published_results_analytic`
- `published_results_local`
- `published_results_eigen` - reaches caraianiLocalGlobalDual, galoisRepOfPolarizedPairLit, localLanglandsExists
- `logDerivOne`
- `published_results_first`
- `zarhin_statement`
- `published_results_arithmetic`
- `every_character_of_literature_of_vWin` - reaches caraianiLocalGlobalDual, galoisRepOfPolarizedPairLit, localLanglandsExists

## Follow-up (JOB 83, post hoc): theorems that apply a field projection to the bundle directly

**This is a candidate explanation of Epstein's "4", found after the pre-registered count did not hold. It is not a test.** It was not pre-registered, E1 and E2 above are unchanged, and I chose the definition of "directly" after seeing the earlier counts.

Set: the 198 theorems with an `OpenLiteratureStatements` binder, less the structure's own three field projections, which leaves **195**. Question: in the theorem's own proof term, is one of the structure's field projection functions applied to that binder itself, or is a `proj` taken of it, with no helper declaration in between? Tool: `tools/literature_direct.py` (new, no test beyond this run; Codex's review wanted). Index `D:\rh-index-pcs1` (`5a4ed377…`). Output `D:\literature-bundles\l1-direct.json` (sha256 begins `8c456687c5834b02`); receipt `results/literature-bundles-direct.receipt.json` (130 s wall, 63 s CPU, peak 4.1 GB).

**Result: 4 of the 195.** No `proj` node on the binder; all four are applications of a projection function.

| Theorem | Field projection applied to the binder |
|---|---|
| `local_langlands_recT_exists_of_literature` | `localLanglandsExists` |
| `pair_u_of_literature` | `galoisRepOfPolarizedPairLit` |
| `carU_local_global_of_literature` | `caraianiLocalGlobalDual` |
| `literature_automorphy` (name does not end `_of_literature`) | `caraianiLocalGlobalDual` |

Notes. Three of these are the three the investigation above already found; the fourth, `literature_automorphy`, is outside the 176 and was only on the wider set. `pair_u_of_literature` reaches two fields in all, but applies only one directly (the other goes through a helper). So under this reading the count is 4, equal to the claim; whether that is how the claim was counted, I do not know, and a count that fits after the fact is weak evidence.

### After Codex's batch 8 review (3 December 2026)

**Still post hoc, still not a test**: the question was chosen after the counts were seen, and reviewing the tool does not change that.

Review C20 found three faults in `tools/literature_direct.py` that could each have changed the count: it left out every theorem *named* under the structure, not exactly the three projections; it counted the binder in any argument slot of a projection application, not only as the receiver; and it dropped the domains of leading lambdas. All three were reproduced on a made-up export first (`tests/check_literature_direct.py`: 10 checks failed before the fix) and fixed. The tool now also keeps a term witness for each theorem, counts a raw `proj` only when it is of this structure, and lists a theorem whose binder it cannot line up as unresolved.

Rerun on the same index: **set 195, direct users 4, unresolved 0. The count and the roster do not move.** The three declarations left out are exactly `O.caraianiLocalGlobalDual`, `O.galoisRepOfPolarizedPairLit`, `O.localLanglandsExists`. The only bundle structure among the binders is `UpperTheory.LiteratureTheorems.OpenLiteratureStatements`.

| Theorem | 2 December | 3 December | Witness (every one: in the body, receiver slot 0, the receiver is the bundle binder) |
|---|---|---|---|
| `carU_local_global_of_literature` | `caraianiLocalGlobalDual` | `caraianiLocalGlobalDual` | `(O.caraianiLocalGlobalDual #0)` at argument 1 |
| `literature_automorphy` | `caraianiLocalGlobalDual` | `caraianiLocalGlobalDual` | `(O.caraianiLocalGlobalDual #0)` at argument 8 |
| `local_langlands_recT_exists_of_literature` | `localLanglandsExists` | `localLanglandsExists` | `(O.localLanglandsExists #0)` at the top of the body |
| `pair_u_of_literature` | `galoisRepOfPolarizedPairLit` | `galoisRepOfPolarizedPairLit` | `(O.galoisRepOfPolarizedPairLit #0)` at argument 3 |

In a witness, `#0` is the de Bruijn index at that place and points to the bundle binder; "argument 3" counts from 0 along the application the term sits in. Each of the three projection functions is `fun self => self.i` with nothing before `self`, so its receiver is argument 0; in the four witnesses the projection is applied to the binder and nothing else.

"O" abbreviates `UpperTheory.LiteratureTheorems.OpenLiteratureStatements`, and theorem names are in `UpperTheory.LiteratureTheorems`. Output `D:/literature-bundles/batch8/l1-direct.json` (sha256 begins `d17b99b39310ede`), with expression ids; receipt `results/literature-bundles-direct-batch8.receipt.json` (124 s wall, 64 s CPU as sampled, peak 4.1 GB). "Direct" still means the theorem's own term only: no helper is followed and no `let` alias.

## After Codex's batch 7 fixes (2 December 2026)

Review C15 found that the walk dropped the domains of leading lambdas, and that a flow it could not follow was reported as "no field used". Both were reproduced on a made-up export (`tests/check_literature_bundles.py`: 4 of 7 checks failed before the fix) and fixed. Rerun on the same index: **no count moves** (176; 8 use a field; 31 mention the binder; wider run 198, 16 including the three projections, 46), no theorem is unresolved, and both output files are byte for byte the earlier ones (`45a6f4b4…`, `8250b962…`). The pre-registered verdicts read as before. Receipts: `results/literature-bundles-batch7.receipt.json`, `results/literature-bundles-batch7-anyname.receipt.json`.

A correction to a sentence above: the walk does not follow a `let` alias; it records it as unfollowed (and now marks such a theorem unresolved). No theorem here has one.

`tools/literature_direct.py` (the follow-up) does not use the changed code and was not rerun or changed; it strips leading lambdas without looking into their domains, as the old walk did.
