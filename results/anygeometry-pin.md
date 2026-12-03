Descriptive. Where `anyGeometry` sits in our index; James's claims are his, and this file makes no judgment on them.

**Our commit is not established to be `40e56bab`.** The only commit our files record for Alpöge's proof is `e50d09817ad81469f737e8f637561e6ccf86c670`, which is not `40e56bab`; see (a). Everything under (b) and (c) is about our index, whatever that commit contains.

# Where `anyGeometry` sits

2 December 2026, Claude Code (JOB 94 of `prompts/CC-9-fixes.md`). Context, as given to me and not checked: jackyreaps (James) says in leanprover-community/riemann-hypothesis issue #12071 that at commit `40e56bab` of Alpöge's archive, `OverIx.lean` sets `anyGeometry := fun _ _ _ => True`. I did not read the issue. Not pre-registered, not a test.

## (a) Which commit our index came from

- Our index (`D:/rh-index-pcs1`, fingerprint `5a4ed377f5628622…`) is of Sutherland's published export `solution.ndjson` (sha256 `5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e`, equal to the published value).
- `../rh-source` is a shallow, sparse clone of `https://github.com/Deicyde/riemann-hypothesis.git` at `e50d09817ad81469f737e8f637561e6ccf86c670` (read from its ref files as plain files; no git command was run there). Its README calls the repository the submission, unmodified, plus what a comparator needs.
- No file I read there says which commit Sutherland's export was built from. `40e56bab` appears in none of the working files there; `anyGeometry` and `OverIx.lean` are not in the sparse copy (about 4.7% of the source files), so its source text cannot be compared here.
- So: **`e50d0981…` is not `40e56bab`.** Whether the two differ in content, and which one the export matches, is not established. This machine also holds the unopened source archive (`lean.tar.gz`, sha256 `9631b4f0…`, equal to the published value); I did not open it, because this job allowed reading in `../rh-source` only.

## (b) The declarations

Every constant of the index with a name part `anyGeometry` or `GeoP`, and `every_character_of_green_v_win`: three constants, one declaration each. **Module:** the export records no modules, none of the three is in our Mathlib name list, and their names do not occur in our sparse copy of the source, so only the namespace is known.

| Declaration | Kind | On `riemannHypothesis`'s reading list | Spine region | Spine depth | Immediate dominator | Direct users |
|---|---|---|---|---|---|---|
| `GlobalTheory.Mem.Top.Bl.anyGeometry` | definition | no (not met by the list's walk) | 1 | 7 | `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` | 14 |
| `GlobalTheory.Mem.Top.Bl.GeoP` | definition | no (not met by the list's walk) | 1 | 7 | `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` | 168 |
| `UpperTheory.Top.every_character_of_green_v_win` | theorem | no (not met by the list's walk) | 23,523 | 7 | `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` | 1 |

The reading list holds the definitions the **statement** of `riemannHypothesis` leads to; its walk does not enter proofs. None of the three is met by it.

A region of 1 means the declaration alone: nothing is reached only through it. The immediate dominator is the lowest declaration every route from `riemannHypothesis` passes through; it need not use the declaration directly.

### The path up the spine (the same above all three)

| Region | Declaration |
|---|---|
| 1 (`anyGeometry`), 1 (`GeoP`), 23,523 (`every_character_of_green_v_win`) | one of the three |
| 543,325 | `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` |
| 849,480 | `UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin` |
| 983,217 | `UpperTheory.FinalTheorems.everyCharacter_of_row` |
| 1,414,944 | `UpperTheory.FinalTheorems.everyCharacter` |
| 1,414,945 | `allChi` |
| 1,417,175 | `rhOfAll` |
| 1,468,390 | `riemannHypothesis` |

All three hang directly from `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` (region 543,325), which hangs from `…every_character_of_literature_of_vWin`, `…everyCharacter_of_row`, `…everyCharacter`, `allChi`, `rhOfAll` and `riemannHypothesis`.

## (c) What `anyGeometry` is, and who mentions it

**Body, as the index has it:** yes, it is a lambda of three arguments whose body is the constant `True`:

```
type  : GlobalTheory.Mem.Top.Bl.GeoP
value : (fun _ : Formalism.BasicNotions.D7, (fun _ : (Formalism.L2.Pj.Core #0), (fun _ : (Formalism.BasicNotions.DivX #1), True)))
```

`GlobalTheory.Mem.Top.Bl.GeoP` is the definition of that type: `(forall _ : Formalism.BasicNotions.D7, (forall _ : (Formalism.L2.Pj.Core #0), (forall _ : (Formalism.BasicNotions.DivX #1), Sort)))` (binder names left out and universe levels not printed; since `True` is a proposition, the final sort is `Prop`).

### The 14 direct users of `anyGeometry`

"Mentions in" says whether the constant occurs in the user's statement (type), in its proof term (a theorem) or body (a definition), or both. A mention in a term does not say what the mention is for.

| User | Kind | Mentions in |
|---|---|---|
| `GlobalTheory.Fc.S0.Open0ProofU.open_orbit_of_unramified_exponents_alt` | theorem | proof term only |
| `GlobalTheory.Fc.S0.StageU.hypotheses_nonempty_of_unramified_exponents_alt` | theorem | type and proof term |
| `GlobalTheory.Fc.StageOneU.member_bundles_large_unramified_exponents_alt` | theorem | type and proof term |
| `GlobalTheory.Mem.Top.Bl.exists_baseLattice_of_pair_alt` | theorem | type and proof term |
| `GlobalTheory.Mem.Top.Bl.exists_baseLattice_of_prime_alt` | theorem | type and proof term |
| `GlobalTheory.Mem.Top.Bl.parametersOfDependence` | definition | body only |
| `GlobalTheory.Mem.Top.Closing.divEx_geoCl` | theorem | type and proof term |
| `GlobalTheory.Mem.Top.Closing.memberE_closing_alt_alt` | theorem | type and proof term |
| `GlobalTheory.Mem.Top.DivRec.divEx_of_ox` | theorem | type and proof term |
| `GlobalTheory.Mem.Top.DivRec.divEx_prov` | theorem | type and proof term |
| `GlobalTheory.T.large_unramified_exponent_bundles_exist_alt` | theorem | type only |
| `GlobalTheory.T.member_exists_baseLattice_alt` | theorem | type only |
| `UpperTheory.GalC.final_of_alt` | theorem | proof term only |
| `UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound` | theorem | proof term only |

Counts: body only 1; proof term only 3; type and proof term 8; type only 2.

### Direct users of the other two

`GeoP`: **168** direct users (body only 4; proof term only 5; type and body 17; type and proof term 106; type only 36). The first 20 by name:

| User | Kind | Mentions in |
|---|---|---|
| `GlobalTheory.ClassSumPinLink.pIota_classSumPin_alt` | theorem | type and proof term |
| `GlobalTheory.Fc.AllAtMemberStage0.allRows_of_open0_alt` | theorem | type and proof term |
| `GlobalTheory.Fc.DivLinked.at_hDivG_main_alt` | theorem | type and proof term |
| `GlobalTheory.Fc.GeoZeroAt.geometricWeakTies_of_linked_ties` | theorem | type and proof term |
| `GlobalTheory.Fc.GoodLinked.largeBasePropertyG_goodRec_alt_alt` | theorem | type and proof term |
| `GlobalTheory.Fc.GoodLinked.linkedAt_goodFTAll` | theorem | type and proof term |
| `GlobalTheory.Fc.GoodLinked.row_good_alt_alt` | theorem | type and proof term |
| `GlobalTheory.Fc.JoinLinked.at_selJ_alt` | theorem | type and proof term |
| `GlobalTheory.Fc.KapLinked.row_kap_of_row_lam_alt_alt` | theorem | type and proof term |
| `GlobalTheory.Fc.LabLinked.row_lab_of_good_alt_alt` | theorem | type and proof term |
| `GlobalTheory.Fc.LabLinked.row_lab_of_good_alt_alt.match_1_1` | definition | type and body |
| `GlobalTheory.Fc.LabLinked.row_lab_of_layer_alt_alt` | theorem | type and proof term |
| `GlobalTheory.Fc.RL.PrimAt.linkedAt_hPA` | theorem | type and proof term |
| `GlobalTheory.Fc.RL.at_row_hLamP_alt_alt` | theorem | type and proof term |
| `GlobalTheory.Fc.RL.at_tie_alt` | theorem | type and proof term |
| `GlobalTheory.Fc.RL.linkedAt_hDcPtG` | theorem | type and proof term |
| `GlobalTheory.Fc.RL.linkedAt_prmR_df_of_cuspRapidDecay` | theorem | type and proof term |
| `GlobalTheory.Fc.StageOne.rowFun_at_gridA_alt` | theorem | type and proof term |
| `GlobalTheory.Fc.StageOne.rowFun_at_gridA_alt.match_1_1` | definition | type and body |
| `GlobalTheory.GeoTies.linked_ties_alt` | theorem | type and proof term |

`every_character_of_green_v_win`: **1** direct user, `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` (proof term only).

## How

- Names: one pass over the index's constants. Reading list: `tools/reading_list.py`'s own walk. Spine: the saved tree `D:/rh-spine/spine-rh-tree.md`. Direct users: the compiled spine walk from `riemannHypothesis` (1,468,390 declarations) and `tools/spine.py`'s walk for the other 28 declarations of the index; then each user's type and value searched for the constant.
- Scripts: written for this question, kept beside the output, not tested beyond this run. Output `D:/anygeometry-pin/pin2.json` (sha256 `4cced2dd7c129425ae1a4130cf8c0445a8f336070d42687b37b1f175aa6d910f`). Receipts: `results/anygeometry-pin.receipt.json` (names) and `results/anygeometry-pin-2.receipt.json` (the rest).
- No kernel was run, and nothing here evaluates any argument.
