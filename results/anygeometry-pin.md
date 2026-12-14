Descriptive. Where `anyGeometry` sits in our index; James's claims are his, and this file makes no judgment on them.

**The source files of Alpöge's published archive match the tree of commit `40e56bab026552e089d7afcfeff08d2defb9c005` of `Deicyde/riemann-hypothesis`, file for file (source check of 4 December 2026). This does not show that the exporter built from a Git checkout of that commit.** The inspected mirror checkout, a different commit, records `e50d09817ad81469f737e8f637561e6ccf86c670`. See (a). Everything under (b) and (c) is about our index.

# Where `anyGeometry` sits

2 December 2026, Claude Code (JOB 94 of `prompts/CC-9-fixes.md`). Context, as given to me and not checked: jackyreaps (James) says in leanprover-community/riemann-hypothesis issue #12071 that at commit `40e56bab` of Alpöge's archive, `OverIx.lean` sets `anyGeometry := fun _ _ _ => True`. I did not read the issue. Not pre-registered, not a test.

## (a) Which commit our index came from

### Source check, added 4 December 2026

Section (a) is now answered for the source files. Dot (GPT), Noesis scout, joined the 14 published parts of Alpöge's archive, confirmed its sha256 `9631b4f0…` against Sutherland's provenance table, and compared every regular file, after stripping the top-level `lean/` folder, with the Git tree of commit `40e56bab026552e089d7afcfeff08d2defb9c005` (tree `e517b335…`) of `Deicyde/riemann-hypothesis`: 175,190 files, all matching by path, Git blob ID and executable bit, none missing, extra or different. GitHub's record of that commit agrees: a root commit titled "Mirror the submission exactly as published", naming the same archive sha256. Claude Code reran the comparison with its own code on 4 December, without reading Dot's, and found the same: 175,190 files, all matching by path, Git blob ID and executable bit (no file on either side is executable), none missing, extra or different; see `results/source-check.md`. Sutherland reports a byte-identical export from a fresh build of that archive, and our index is of his published export (`5ea74b91…`). So the commit and the published archive contain the same `anyGeometry` source text, the one jackyreaps pinned at `40e56bab`. Sutherland reports that rebuilding the archive reproduced the published export indexed here. Which copy of the source the original exporter read is not established; in particular this does not show that it built from a Git checkout of that commit. It also says nothing about correctness. (Wording changed on 4 December after Codex's review C26.) No Lean was rebuilt. Dot (OpenAI) made the source comparison and Claude Code (Anthropic) reran it. AI stone candidate P01 awaits the dated written expectation. (14 December 2026: that writing was located and P01 is now AI stone A12; see [p01-03-evidence.md](p01-03-evidence.md).)

### Earlier text of (a), 2 December 2026

Kept as written, with its addition of 3 December. Where it says the commit is not established, or that we have no copy of `40e56bab` to compare with, the source check above is later.

- Our index (`D:/rh-index-pcs1`, fingerprint `5a4ed377f5628622…`) is of Sutherland's published export `solution.ndjson` (sha256 `5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e`, equal to the published value).
- `../rh-source` is a shallow, sparse clone of `https://github.com/Deicyde/riemann-hypothesis.git` at `e50d09817ad81469f737e8f637561e6ccf86c670` (read from its ref files as plain files; no git command was run there). Its README calls the repository the submission, unmodified, plus what a comparator needs.
- No file I read there says which commit Sutherland's export was built from. `40e56bab` appears in none of the working files there; `anyGeometry` and `OverIx.lean` are not in the sparse copy (about 4.7% of the source files), so its source text cannot be compared here.
- So: **the source revision of the indexed export is unestablished**, including whether it was `40e56bab`. `e50d0981…` is what the mirror checkout records; no record I have ties it, or any other revision, to the export's digest. This machine also holds the unopened source archive (`lean.tar.gz`, sha256 `9631b4f0…`, equal to the published value); I did not open it, because this job allowed reading in `../rh-source` only.

#### Added 3 December 2026: what the source archive shows (JOB 103 of `prompts/CC-10-morning.md`)

**Whether the export's source is `40e56bab`: still not established.** It is neither shown to be nor shown not to be.

I read the archive named above, `lean.tar.gz` (239,275,554 bytes, sha256 recomputed in this pass: `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`, the published value). I listed it and extracted three files into `D:/rh-archive-peek/`; no other file's contents were read, and nothing was built or run from it.

**Nothing in the archive names a commit, as far as its headers and file names go.** It holds 175,190 entries, all regular files under `lean/`. There is no global tar header (where `git archive` writes the commit id), the gzip header carries no name or comment, its time and every file's time are zero, owners are blank, and no path has a `.git` entry or a part beginning "version", contains "commit" or "revision", or holds a mixed run of 8 to 40 hex digits that could be an id. I did not search inside the other files.

**`anyGeometry` in the archive's source agrees with the index.** In `lean/src/Development/AbelianVarietyTheory/Definitions/AutomorphicMembership/OverIx.lean`, inside `namespace GlobalTheory.Mem.Top.Bl`:

```lean
abbrev GeoP : Type 1 := ∀ D : D7, Formalism.L2.Pj.Core D → DivX D → Prop

def anyGeometry : GeoP := fun _ _ _ => True
```

The index has `anyGeometry : GeoP` as a lambda over three arguments (`D7`, `Core #0`, `DivX #1`) returning `True`, and `GeoP` as the matching function type into a sort; the source says that sort is `Prop`. The line setting `anyGeometry` contains, word for word, what James quotes. `every_character_of_green_v_win` in `TopPlug.lean` has the hypotheses, conclusion and one-line body that the index shows. This is a reading of three declarations, not a comparison of the archive with the export as a whole.

**What ties the archive to the export.** On 30 November we recorded that Sutherland's page lists this archive, with this sha256, in the table of the run (`results/stage5-v0.md` on `main`; the page was not re-read today). I did not rebuild the export from it.

**Why `40e56bab` stays open.** The archive carries no commit id, and I have no copy of that commit to compare with. The same line of source can stand in many commits, so finding it does not identify one. The mirror commit `e50d0981…` is a different hash, in a different repository; nothing here compares it with the archive.

**How someone with James's commit can compare these three files.** The git blob ids of the archive's copies are below; `git rev-parse 40e56bab:<path in that repository>` gives the ids there. Equal ids would show those files are identical, not that the whole source is.

| File in the archive | Holds | Bytes | sha256 | git blob id |
|---|---|---|---|---|
| `lean/src/Development/AbelianVarietyTheory/Definitions/AutomorphicMembership/OverIx.lean` | `GeoP`, `anyGeometry` | 2,613 | `b9ba78e313f6c7a601d87a1672429122d7f976a0afdd8bae8e4efed68a7215df` | `c5fd1ea624b8f2b29dc0f84e3261431f0e679c5c` |
| `lean/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopPlug.lean` | `every_character_of_green_v_win` | 1,667 | `7d1d7972a4abe1284c5e4da9dd65a6eb605b06efb5e993b298fe5aaed88e9adf` | `c51cb6b5bd4bf2944ace89e00a2990da16bd519a` |
| `lean/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/DefiniteSideCondition.lean` | `GlobalTheory.Fc.DefiniteSideCondition` | 4,565 | `4f1a7a434565fda3b4199f25bc0a4d932a6ecdc0dcb32250035c8731c3b693a4` | `20faffb511e2f7d2e6ad9e288307bc443d3c4174` |

The paths also give what (b) could not: the source files of `GeoP`, `anyGeometry` and `every_character_of_green_v_win` are the first two above, if the export was built from this archive.

Listing and listing receipt: `D:/rh-archive-peek/listing.txt` and `results/anygeometry-pin-archive.receipt.json` (16 s). `tar -tzf` lists the same number of entries; its output differs from the listing only on names with non-ASCII characters, which the Windows `tar` prints differently.

Wording in the opening, (a), (b) and (c) corrected on 3 December 2026 after Codex's review C23; no figure changed.

## (b) The declarations

Every constant of the index with a name part `anyGeometry` or `GeoP`, and `every_character_of_green_v_win`: three constants, one declaration each. **Module:** the export records no modules, none of the three is in our Mathlib name list, and their names do not occur in our sparse copy of the source, so only the namespace is known.

| Declaration | Kind | On `riemannHypothesis`'s reading list | Spine region | Spine depth | Immediate dominator | Direct users |
|---|---|---|---|---|---|---|
| `GlobalTheory.Mem.Top.Bl.anyGeometry` | definition | no (not met by the list's walk) | 1 | 7 | `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` | 14 |
| `GlobalTheory.Mem.Top.Bl.GeoP` | definition | no (not met by the list's walk) | 1 | 7 | `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` | 168 |
| `UpperTheory.Top.every_character_of_green_v_win` | theorem | no (not met by the list's walk) | 23,523 | 7 | `UpperTheory.Lit.every_character_of_theta_integrals_local_matching` | 1 |

The reading list's walk (`tools/reading_list.py`) starts at the **statement** of `riemannHypothesis`, not its proof. A declaration of theorem kind that it meets is listed apart and not entered: neither its proof nor its statement is walked. A definition that it meets is walked through both its type and its value, so **a proof written inline in a definition's value is walked** like the rest of the value (and so is a proof declared as a definition). None of the three is met at all: not on the list, and not among the theorems met.

On a made-up export built to show the difference (`tests/check_reading_list_inline.py`): definition `inline` passes a proof written inline, referring to `X`; definition `separate` passes a theorem `lemma` whose proof is the same, referring to `Y`. The statement of the top theorem mentions both definitions. The tool's output:

```
reading list:             A, P, Rel, X, inline, separate, use
theorems met, not entered: lemma
```

`X` is on the list; `lemma` is met and not entered, so `Y` is not met.

A region of 1 means the declaration alone: nothing is reached only through it. For a target, its immediate dominator is the closest **other** declaration to the target that every route from `riemannHypothesis` **to the target** passes through; it need not use the target directly.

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

**Body, as the index has it:** the indexed value is a three-argument lambda returning `True`:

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
