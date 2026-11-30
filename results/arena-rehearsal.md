# Rehearsal on the Lean Kernel Arena's test exports

2026-11-30. Made by `tools/arena_rehearsal.py` (full record: `arena-rehearsal.json`).

## The files

| | |
|---|---|
| Downloaded from | `https://arena.lean-lang.org/lean-arena-tests.tar.gz`, the official arena site |
| When | 2026-11-30 07:41 UTC |
| SHA-256 | `c0c72c746c69c5c02d728a18012cd40cc6c4a6518842539675300ae55e03d18f` |
| Size | 8,788,234 bytes; 56,134,051 unpacked |
| Contents | 237 `.ndjson` exports: 140 under `good/`, 97 under `bad/` |

The files are not copied into this repository. The link serves the current suite, so a later download may differ; the SHA-256 says which one this was.

## Result

**The two builders agree on all 237 tests, and nothing crashed.**

| | `good/` | `bad/` |
|---|---|---|
| Tests | 140 | 97 |
| Both build, every index file identical, same fingerprint | 138 | 97 |
| Both refuse, same rule | 2 | 0 |
| Builders disagree | 0 | 0 |
| Crashes | 0 | 0 |

**Accepting a `bad` test is expected.** The builders store an export; they do not check proofs. All 97 `bad` tests built, so this says nothing about whether they are bad.

## The two `good` tests we refuse

- `good/other/level-index-out-of-order.ndjson`: R4 (`line 2: R4: level id 2 where 1 was due (ids must be dense and ascending from 1)`)
- `good/other/sparse-name-index.ndjson`: R4 (`line 1: R4: name id 2 where 1 was due (ids must be dense and ascending from 1)`)

Both are exports whose ids are sparse or out of order, which the arena counts as valid. `pcs-index/1` requires dense, ascending ids (INDEX.md, rule R4), so this is **a limit of our format, not a builder fault**: an exporter other than lean4export could produce files we cannot index. Whether to widen the format is a decision for later.

**Known limit, recorded 2026-11-30:** `pcs-index/1` refuses these two valid exports (`good/other/level-index-out-of-order`, `good/other/sparse-name-index`). INDEX.md and both builders are unchanged.

## Path finder smoke test

`tools/path_find.py` run once on each accepted `good` test, from its last theorem.

| | |
|---|---|
| Accepted `good` tests | 138 |
| With a theorem, and run | **58, all finished** |
| With no theorem at all, so not run | 80 |
| Needed declarations per run | 1 to 2326 |
| Runs naming something the export lacks | 0 |

This checks only that it runs. Nothing independent says its answers on these files are right.

## Also seen

10 tests (1 `good`, 9 `bad`) hold lines not written the standard way. Both builders kept those lines verbatim ("exception lines"), identically.

Compiled builder built with `leanprover--lean4---v4.36.0\bin\clang.exe`. The whole run took 53 s.

## Every test

Result is what **both** builders did. Fingerprint is the first 12 characters, equal for both.

| Test | Result | Fingerprint (both) | Exception lines | Path finder: needed |
|---|---|---|---|---|
| `bad/bugs/closure-level-subst.ndjson` | accepted | `c4bf186f3c9b` | 2 |  |
| `bad/bugs/const-level-arity.ndjson` | accepted | `83009981cf3b` |  |  |
| `bad/bugs/constlevels.ndjson` | accepted | `73e36beba7e6` |  |  |
| `bad/bugs/ctor-num-fields.ndjson` | accepted | `d9a34df92b20` |  |  |
| `bad/bugs/eta-ctor-alias.ndjson` | accepted | `85489de56ddf` |  |  |
| `bad/bugs/inductive-forged-all.ndjson` | accepted | `c7bf8d4eb52d` |  |  |
| `bad/bugs/k-rec-conv.ndjson` | accepted | `ab0716cacae1` |  |  |
| `bad/bugs/large-elim-param.ndjson` | accepted | `c85a04a7c466` | 82 |  |
| `bad/bugs/large-elim-prop-bool.ndjson` | accepted | `4a9b7fbd1ae9` |  |  |
| `bad/bugs/level-imax-leq.ndjson` | accepted | `6a9a3313ee11` | 40 |  |
| `bad/bugs/level-imax-normalization.ndjson` | accepted | `b31e385d6248` | 41 |  |
| `bad/bugs/loose-bvar-value.ndjson` | accepted | `d23b78eadd93` |  |  |
| `bad/bugs/nat-log2-not-native-bad.ndjson` | accepted | `391f41099c3e` | 766 |  |
| `bad/bugs/nat-rec-k-lie.ndjson` | accepted | `b7dd7c245514` |  |  |
| `bad/bugs/nat-rec-rules.ndjson` | accepted | `24a763e0cccf` | 63 |  |
| `bad/bugs/nested-name-capture.ndjson` | accepted | `d29334a079b3` | 2 |  |
| `bad/bugs/nested-rec-hijack.ndjson` | accepted | `1e758a0566b2` |  |  |
| `bad/bugs/nested-rec-rule-nfields.ndjson` | accepted | `264754274c5b` |  |  |
| `bad/bugs/nested-unused-param.ndjson` | accepted | `7a5e4d557575` |  |  |
| `bad/bugs/open-term-cache-context.ndjson` | accepted | `8b4157ffe90f` |  |  |
| `bad/bugs/orphan-rec.ndjson` | accepted | `29960a785e36` |  |  |
| `bad/bugs/pi-closure-context.ndjson` | accepted | `090592f47c22` | 2 |  |
| `bad/bugs/proj-non-structure.ndjson` | accepted | `165f0eb6251e` |  |  |
| `bad/bugs/proj-of-imax-prop.ndjson` | accepted | `118f656ed888` |  |  |
| `bad/bugs/proj-of-param-prop.ndjson` | accepted | `177d0eec4b61` |  |  |
| `bad/bugs/proj-of-stuck-prop.ndjson` | accepted | `499f6c089979` |  |  |
| `bad/bugs/proj-of-subst-prop.ndjson` | accepted | `bb6163cbee34` |  |  |
| `bad/bugs/quot-bad-type.ndjson` | accepted | `0075d76d2294` |  |  |
| `bad/bugs/rec-k-lie.ndjson` | accepted | `46615def6666` |  |  |
| `bad/bugs/rec-missing-ih.ndjson` | accepted | `3f9745270197` |  |  |
| `bad/bugs/rec-of-subst-prop.ndjson` | accepted | `49d37c820e8a` |  |  |
| `bad/bugs/rec-rule-proof-irrel-nested.ndjson` | accepted | `0dfb4cd0d6d0` |  |  |
| `bad/bugs/rec-rule-proof-irrel.ndjson` | accepted | `d414b6f3ca91` |  |  |
| `bad/bugs/rec-rule-wrong-arg.ndjson` | accepted | `bf368748374b` |  |  |
| `bad/bugs/rec-type-proof-irrel.ndjson` | accepted | `85c3ff82b1ce` |  |  |
| `bad/bugs/str-lit-utf8-bad.ndjson` | accepted | `a25423560a84` |  |  |
| `bad/bugs/unit-rec-rule.ndjson` | accepted | `45078b48fece` |  |  |
| `bad/other/extra-rec.ndjson` | accepted | `945f0420f663` |  |  |
| `bad/other/inductive-undeclared-universe.ndjson` | accepted | `e539a6a1ce58` | 22 |  |
| `bad/other/nat-lit-add-bad.ndjson` | accepted | `771ace34326e` |  |  |
| `bad/other/orphan-ctor.ndjson` | accepted | `ee71ecfe5233` |  |  |
| `bad/other/proj-of-prop.ndjson` | accepted | `f020f392da6c` |  |  |
| `bad/perf/ite-taken-branch-bad.ndjson` | accepted | `3925df48e2e2` |  |  |
| `bad/perf/loop-unfolded-once-bad.ndjson` | accepted | `958a078f46e6` |  |  |
| `bad/perf/proj-applied-struct-arg-bad.ndjson` | accepted | `0a4de1e3f3cc` |  |  |
| `bad/perf/proj-applied-struct-bad.ndjson` | accepted | `9146a9792125` |  |  |
| `bad/perf/refute-cheap-first.ndjson` | accepted | `9f7e92669f46` |  |  |
| `bad/perf/refute-cheap-last.ndjson` | accepted | `c77b5b1b76de` |  |  |
| `bad/perf/short-circuit-and-bad.ndjson` | accepted | `2fde9845b0ae` |  |  |
| `bad/perf/unfold-before-literal-bad.ndjson` | accepted | `cc88d3e6fb30` |  |  |
| `bad/tutorial/002_badDef.ndjson` | accepted | `90cd853437ce` |  |  |
| `bad/tutorial/009_forallSortBad.ndjson` | accepted | `f924c0afd222` |  |  |
| `bad/tutorial/010_nonTypeType.ndjson` | accepted | `f37563c905ef` |  |  |
| `bad/tutorial/011_nonTypeAxiom.ndjson` | accepted | `6ceeb03f8ef8` |  |  |
| `bad/tutorial/012_nonPropThm.ndjson` | accepted | `03cb655049dd` |  |  |
| `bad/tutorial/014_selfProof.ndjson` | accepted | `cfc317c32d7e` |  |  |
| `bad/tutorial/019_tut06_bad01.ndjson` | accepted | `f30d4a2f5ae8` |  |  |
| `bad/tutorial/046_inductBadNonSort.ndjson` | accepted | `8b6c81f5830c` |  |  |
| `bad/tutorial/047_inductBadNonSort2.ndjson` | accepted | `647c0966e7c6` |  |  |
| `bad/tutorial/048_inductLevelParam.ndjson` | accepted | `ca407267a73d` |  |  |
| `bad/tutorial/049_inductTooFewParams.ndjson` | accepted | `88426151d2e6` |  |  |
| `bad/tutorial/050_inductWrongCtorParams.ndjson` | accepted | `c6b30904fe88` |  |  |
| `bad/tutorial/051_inductWrongCtorResParams.ndjson` | accepted | `3cf14701a509` |  |  |
| `bad/tutorial/052_inductWrongCtorResLevel.ndjson` | accepted | `336791a2cefb` |  |  |
| `bad/tutorial/053_inductInIndex.ndjson` | accepted | `ebf89afd2158` |  |  |
| `bad/tutorial/054_indNeg.ndjson` | accepted | `5c0ab9c3b31b` |  |  |
| `bad/tutorial/056_reduceCtorType.mk.ndjson` | accepted | `07fcb88dd996` |  |  |
| `bad/tutorial/057_indNegReducible.ndjson` | accepted | `bde9fbb0febe` |  |  |
| `bad/tutorial/061_typeWithTooHighTypeField.mk.ndjson` | accepted | `7517ff96586a` |  |  |
| `bad/tutorial/073_BogusRecursor.ndjson` | accepted | `4e7ba6a537fe` |  |  |
| `bad/tutorial/087_projOutOfRange.ndjson` | accepted | `9a893d7f3b05` |  |  |
| `bad/tutorial/088_projNotStruct.ndjson` | accepted | `e98eae94e3e7` |  |  |
| `bad/tutorial/090_projProp2.ndjson` | accepted | `89f262dc8d50` |  |  |
| `bad/tutorial/092_projProp4.ndjson` | accepted | `5d4b88c07526` |  |  |
| `bad/tutorial/093_projProp5.ndjson` | accepted | `82680989745c` |  |  |
| `bad/tutorial/094_projProp6.ndjson` | accepted | `2e63f1eb1727` |  |  |
| `bad/tutorial/096_projIndexData.ndjson` | accepted | `8df740b9cb5e` |  |  |
| `bad/tutorial/097_projIndexData2.ndjson` | accepted | `5b8639842985` |  |  |
| `bad/tutorial/100_ruleKbad.ndjson` | accepted | `6a7930519c95` |  |  |
| `bad/tutorial/101_ruleKAcc.ndjson` | accepted | `12e8843bf7ec` |  |  |
| `bad/tutorial/105_proofIrrelevanceBad.ndjson` | accepted | `9cc9980a7d03` |  |  |
| `bad/tutorial/111_indexedUnitEta.ndjson` | accepted | `6158203c1526` |  |  |
| `bad/tutorial/113_indexedStructEta.ndjson` | accepted | `77c034022423` |  |  |
| `bad/tutorial/116_funEtaBad.ndjson` | accepted | `de04dbca9ffd` |  |  |
| `bad/tutorial/117_reflOccLeft.ndjson` | accepted | `d85f7237a1cd` |  |  |
| `bad/tutorial/118_reflOccInIndex.ndjson` | accepted | `897959d3f3ea` |  |  |
| `bad/tutorial/125_accRecNoEta.ndjson` | accepted | `201eb5467e6c` |  |  |
| `bad/tutorial/132_dup_defs.ndjson` | accepted | `47e5eed8272b` |  |  |
| `bad/tutorial/133_dup_ind_def.ndjson` | accepted | `8d6c93386552` |  |  |
| `bad/tutorial/134_dup_ctor_def.ndjson` | accepted | `37a312b7ac33` |  |  |
| `bad/tutorial/135_dup_rec_def.ndjson` | accepted | `e6e63a10d19f` |  |  |
| `bad/tutorial/136_misnamed_rec_user.ndjson` | accepted | `c4e549c2d933` |  |  |
| `bad/tutorial/137_dup_rec_def2.ndjson` | accepted | `6c564b933f36` |  |  |
| `bad/tutorial/138_dup_ctor_rec.ndjson` | accepted | `d6f6bdd04031` |  |  |
| `bad/tutorial/139_DupConCon.ndjson` | accepted | `8b8c236c4a2f` |  |  |
| `bad/tutorial/140_falseFromUnsafe.ndjson` | accepted | `d8ced6f1b4e3` |  |  |
| `bad/tutorial/141_falseFromPartial.ndjson` | accepted | `614683fd99f0` |  |  |
| `good/bugs/nat-log2-not-native.ndjson` | accepted | `4db671d0122b` | 761 | 3 |
| `good/bugs/nat-shift-huge.ndjson` | accepted | `7422ddda7a1b` |  | 31 |
| `good/bugs/str-lit-utf8.ndjson` | accepted | `c85d32262b77` |  | 294 |
| `good/corner-cases/proof-param-ok.ndjson` | accepted | `f7c228b3ae5a` |  | no theorem |
| `good/init-prelude.ndjson` | accepted | `2792619b3839` |  | 2 |
| `good/other/level-index-out-of-order.ndjson` | refused R4 | none |  |  |
| `good/other/nat-lit-add.ndjson` | accepted | `13124f5a6a7a` |  | 15 |
| `good/other/nat-lit-ble.ndjson` | accepted | `38f9560168dc` |  | 16 |
| `good/other/nat-lit-sub.ndjson` | accepted | `6cb9fbfcfb30` |  | 19 |
| `good/other/sparse-name-index.ndjson` | refused R4 | none |  |  |
| `good/perf/app-lam.ndjson` | accepted | `bbf5d3c100d8` |  | no theorem |
| `good/perf/args-before-unfold.ndjson` | accepted | `1b731de11f83` |  | 4 |
| `good/perf/beta-ladder.ndjson` | accepted | `9ea7a3ef912c` |  | 11 |
| `good/perf/church-numerals.ndjson` | accepted | `575b1545bb9c` |  | 3 |
| `good/perf/discarded-argument-match.ndjson` | accepted | `8463f9afef93` |  | 16 |
| `good/perf/discarded-argument.ndjson` | accepted | `5ee5818a0e9f` |  | 5 |
| `good/perf/folded-constant-first.ndjson` | accepted | `5b5e0fe14750` |  | 8 |
| `good/perf/folded-constant-last.ndjson` | accepted | `e3caba7bcbac` |  | 8 |
| `good/perf/fueled-chain.ndjson` | accepted | `9389eb8056e4` |  | 143 |
| `good/perf/gf3-matrix-product.ndjson` | accepted | `babcf91e7348` |  | 363 |
| `good/perf/grind-field-kernel-cancel.ndjson` | accepted | `7d8b65fb3d2f` |  | 787 |
| `good/perf/grind-ring-5.ndjson` | accepted | `3997bf4788c9` |  | 2326 |
| `good/perf/identical-nesting.ndjson` | accepted | `e014673b52a5` |  | 7 |
| `good/perf/irrelevance-before-evaluation.ndjson` | accepted | `bfda6400ee1a` |  | 6 |
| `good/perf/irrelevance-refutes.ndjson` | accepted | `7cf1a5be1f33` |  | 8 |
| `good/perf/ite-taken-branch.ndjson` | accepted | `7a14482ce18f` |  | 1434 |
| `good/perf/let-fold.ndjson` | accepted | `5d1366eccf65` |  | 156 |
| `good/perf/let-ladder.ndjson` | accepted | `0e1312c9292e` |  | no theorem |
| `good/perf/loop-unfolded-once.ndjson` | accepted | `43fff0b03f3e` |  | 1364 |
| `good/perf/magma-list-deep-n21.ndjson` | accepted | `9a5366aa9c6c` |  | 12 |
| `good/perf/magma-list-deep-n36.ndjson` | accepted | `d1ff12f18165` |  | 12 |
| `good/perf/magma-list-pair-n21.ndjson` | accepted | `765a5a21518e` |  | 56 |
| `good/perf/magma-list-pair-n7.ndjson` | accepted | `782a479a5700` |  | 56 |
| `good/perf/proj-app-lazy-delta.ndjson` | accepted | `64e76967a8e3` |  | 69 |
| `good/perf/proj-applied-struct.ndjson` | accepted | `9d5f3933cb27` |  | 61 |
| `good/perf/proj-cheap-struct.ndjson` | accepted | `0a670cc0c2fc` |  | 56 |
| `good/perf/proj-lazy-struct.ndjson` | accepted | `84db666e2b82` |  | 30 |
| `good/perf/proj-stuck-struct.ndjson` | accepted | `bbcdf4782ef4` |  | 31 |
| `good/perf/prop-struct-projections.ndjson` | accepted | `611950e0952f` |  | 222 |
| `good/perf/repeated-subproblem.ndjson` | accepted | `b5b66bd292d1` |  | 4 |
| `good/perf/shared-subterm.ndjson` | accepted | `2ed5354f2546` |  | 7 |
| `good/perf/shift-cascade.ndjson` | accepted | `d7e36c93e0d3` |  | no theorem |
| `good/perf/short-circuit-and.ndjson` | accepted | `425b4720905c` |  | 1320 |
| `good/perf/unfold-before-literal-fallback.ndjson` | accepted | `c1c3fe953380` |  | 38 |
| `good/perf/unfold-before-literal.ndjson` | accepted | `86a4c69c53bf` |  | 38 |
| `good/perf/unroll-versus-evaluate.ndjson` | accepted | `04aeb4fcdb45` |  | 4 |
| `good/tutorial/001_basicDef.ndjson` | accepted | `912040d2d89a` |  | no theorem |
| `good/tutorial/003_arrowType.ndjson` | accepted | `c78c41a85a5a` |  | no theorem |
| `good/tutorial/004_dependentType.ndjson` | accepted | `f2e1ac7db5ea` |  | no theorem |
| `good/tutorial/005_constType.ndjson` | accepted | `84981e431097` |  | no theorem |
| `good/tutorial/006_betaReduction.ndjson` | accepted | `cef695de7dd4` |  | no theorem |
| `good/tutorial/007_betaReduction2.ndjson` | accepted | `bfa05842989b` |  | no theorem |
| `good/tutorial/008_forallSortWhnf.ndjson` | accepted | `b0ca499197f7` |  | no theorem |
| `good/tutorial/013_thmProof.ndjson` | accepted | `fc0b46158098` |  | 1 |
| `good/tutorial/015_levelComp1.ndjson` | accepted | `4e5b50bb45c1` |  | no theorem |
| `good/tutorial/016_levelComp2.ndjson` | accepted | `1b758e7cd305` |  | no theorem |
| `good/tutorial/017_levelComp3.ndjson` | accepted | `6fefe128e672` |  | no theorem |
| `good/tutorial/018_levelParams.ndjson` | accepted | `037560126955` |  | no theorem |
| `good/tutorial/020_levelComp4.ndjson` | accepted | `57e9910ef648` |  | no theorem |
| `good/tutorial/021_levelComp5.ndjson` | accepted | `c4dfd6e3a94f` |  | no theorem |
| `good/tutorial/022_imax1.ndjson` | accepted | `27ab021d7ffa` |  | no theorem |
| `good/tutorial/023_imax2.ndjson` | accepted | `4f552196207e` |  | no theorem |
| `good/tutorial/024_levelMaxComm.ndjson` | accepted | `1fa526659f4b` |  | no theorem |
| `good/tutorial/025_levelMaxAssoc.ndjson` | accepted | `f7eda284eb44` |  | no theorem |
| `good/tutorial/026_levelMaxIdem.ndjson` | accepted | `6b4f706349c3` |  | no theorem |
| `good/tutorial/027_levelMaxAbsorb.ndjson` | accepted | `de064ef00d87` |  | no theorem |
| `good/tutorial/028_inferVar.ndjson` | accepted | `fabf88c3cd85` |  | no theorem |
| `good/tutorial/029_defEqLambda.ndjson` | accepted | `af6717adf567` |  | no theorem |
| `good/tutorial/030_peano1.ndjson` | accepted | `c5d54166e953` |  | 6 |
| `good/tutorial/031_peano2.ndjson` | accepted | `7ba9d35c238c` |  | 7 |
| `good/tutorial/032_peano3.ndjson` | accepted | `9a5efc4bf640` |  | 9 |
| `good/tutorial/033_letType.ndjson` | accepted | `5ec44aba503b` |  | no theorem |
| `good/tutorial/034_letTypeDep.ndjson` | accepted | `6b54d26220b0` |  | no theorem |
| `good/tutorial/035_letRed.ndjson` | accepted | `3b6494b0fc9c` |  | no theorem |
| `good/tutorial/036_empty.ndjson` | accepted | `6b3eb37150f3` |  | no theorem |
| `good/tutorial/037_boolType.ndjson` | accepted | `10202d1355e2` |  | no theorem |
| `good/tutorial/038_twoBool.ndjson` | accepted | `083d3a5dec3e` |  | no theorem |
| `good/tutorial/039_andType.ndjson` | accepted | `34b2f7fa9202` |  | no theorem |
| `good/tutorial/040_prodType.ndjson` | accepted | `011500edcc73` |  | no theorem |
| `good/tutorial/041_pprodType.ndjson` | accepted | `70e91239da71` |  | no theorem |
| `good/tutorial/042_pUnitType.ndjson` | accepted | `021038810bc3` |  | no theorem |
| `good/tutorial/043_eqType.ndjson` | accepted | `36e0a99b0a8e` |  | no theorem |
| `good/tutorial/044_natDef.ndjson` | accepted | `47f80b7fd26d` |  | no theorem |
| `good/tutorial/045_rbTreeDef.ndjson` | accepted | `3e72bf5939e9` |  | no theorem |
| `good/tutorial/055_reduceCtorParam.mk.ndjson` | accepted | `0e53b1e7622d` |  | no theorem |
| `good/tutorial/058_predWithTypeField.ndjson` | accepted | `7e0b94bffaf5` |  | no theorem |
| `good/tutorial/059_typeWithTypeField.ndjson` | accepted | `8d976132223e` |  | no theorem |
| `good/tutorial/060_typeWithTypeFieldPoly.ndjson` | accepted | `049742abff7a` |  | no theorem |
| `good/tutorial/062_emptyRec.ndjson` | accepted | `e16af39bfe9b` |  | no theorem |
| `good/tutorial/063_boolRec.ndjson` | accepted | `02c98d07d075` |  | no theorem |
| `good/tutorial/064_twoBoolRec.ndjson` | accepted | `cb00e37e26ef` |  | no theorem |
| `good/tutorial/065_andRec.ndjson` | accepted | `42b5589a7070` |  | no theorem |
| `good/tutorial/066_prodRec.ndjson` | accepted | `b208dfb4b35d` |  | no theorem |
| `good/tutorial/067_pprodRec.ndjson` | accepted | `f2a61f9dfe56` |  | no theorem |
| `good/tutorial/068_punitRec.ndjson` | accepted | `48b6b78725e8` |  | no theorem |
| `good/tutorial/069_eqRec.ndjson` | accepted | `f71091e8b6a0` |  | no theorem |
| `good/tutorial/070_nRec.ndjson` | accepted | `8bf67352b103` |  | no theorem |
| `good/tutorial/071_rbTreeRef.ndjson` | accepted | `aa36652878ef` |  | no theorem |
| `good/tutorial/072_boolPropRec.ndjson` | accepted | `72697b6eac61` |  | no theorem |
| `good/tutorial/074_existsRec.ndjson` | accepted | `869605a2831d` |  | no theorem |
| `good/tutorial/075_typeSingletonRecReduction.ndjson` | accepted | `00e35cadf703` |  | no theorem |
| `good/tutorial/076_sortElimPropRec.ndjson` | accepted | `6af4050e2ff3` |  | no theorem |
| `good/tutorial/077_sortElimProp2Rec.ndjson` | accepted | `ce744182b37a` |  | no theorem |
| `good/tutorial/078_boolRecEqns.ndjson` | accepted | `6b7a6f11d58b` |  | 3 |
| `good/tutorial/079_prodRecEqns.ndjson` | accepted | `589c48a31878` |  | 2 |
| `good/tutorial/080_nRecReduction.ndjson` | accepted | `6d6c609a2f8c` |  | 5 |
| `good/tutorial/081_listRecReduction.ndjson` | accepted | `7275ee7a39f0` |  | 6 |
| `good/tutorial/082_RBTree.id_spec.ndjson` | accepted | `0f309708a2f8` |  | 6 |
| `good/tutorial/083_And.right.ndjson` | accepted | `0083dd273040` |  | 1 |
| `good/tutorial/084_Prod.snd.ndjson` | accepted | `7584e92f516e` |  | no theorem |
| `good/tutorial/085_PProd.snd.ndjson` | accepted | `5106b0ef4c13` |  | no theorem |
| `good/tutorial/086_PSigma.snd.ndjson` | accepted | `2e97027e3e7e` |  | no theorem |
| `good/tutorial/089_projProp1.ndjson` | accepted | `8b8dce576a5e` |  | no theorem |
| `good/tutorial/091_projProp3.ndjson` | accepted | `ee8f26a2b053` |  | no theorem |
| `good/tutorial/095_projDataIndexRec.ndjson` | accepted | `24e4890873f3` |  | no theorem |
| `good/tutorial/098_projRed.ndjson` | accepted | `c684701042db` |  | no theorem |
| `good/tutorial/099_ruleK.ndjson` | accepted | `6288dd53646d` |  | 2 |
| `good/tutorial/102_aNatLit.ndjson` | accepted | `0ef45b8735d1` |  | no theorem |
| `good/tutorial/103_natLitEq.ndjson` | accepted | `43a446622f01` |  | 2 |
| `good/tutorial/104_proofIrrelevance.ndjson` | accepted | `9307a6f8a098` |  | no theorem |
| `good/tutorial/106_proofIrrelevanceWhnf.ndjson` | accepted | `e76a2e546416` |  | no theorem |
| `good/tutorial/107_proofIrrelevanceUnderBinder.ndjson` | accepted | `a40bf4c81b2b` |  | no theorem |
| `good/tutorial/108_unitEta1.ndjson` | accepted | `8110a73b19d3` |  | no theorem |
| `good/tutorial/109_unitEta2.ndjson` | accepted | `c998b9fefeaf` |  | no theorem |
| `good/tutorial/110_unitEta3.ndjson` | accepted | `7fdaec2a2f79` |  | no theorem |
| `good/tutorial/112_structEta.ndjson` | accepted | `399ca7e79584` |  | no theorem |
| `good/tutorial/114_funEta.ndjson` | accepted | `124cf79af327` |  | 2 |
| `good/tutorial/115_funEtaDep.ndjson` | accepted | `2fce4d35f511` |  | 2 |
| `good/tutorial/119_reduceCtorParamRefl.mk.ndjson` | accepted | `76aaceabeb4e` |  | no theorem |
| `good/tutorial/120_reduceCtorParamRefl2.mk.ndjson` | accepted | `3a9a676c08dd` |  | no theorem |
| `good/tutorial/121_rTreeRec.ndjson` | accepted | `a1be2fc3cd3a` |  | no theorem |
| `good/tutorial/122_rtreeRecReduction.ndjson` | accepted | `e93b07e47a87` |  | 5 |
| `good/tutorial/123_accRecType.ndjson` | accepted | `863132a13656` |  | no theorem |
| `good/tutorial/124_accRecReduction.ndjson` | accepted | `675925ec3a38` |  | 3 |
| `good/tutorial/126_quotMkType.ndjson` | accepted | `4a98d9c11507` |  | no theorem |
| `good/tutorial/127_quotIndType.ndjson` | accepted | `f63c5f612df0` |  | no theorem |
| `good/tutorial/128_quotLiftType.ndjson` | accepted | `f8893978a85b` |  | no theorem |
| `good/tutorial/129_quotSoundType.ndjson` | accepted | `0a5f83ad2ad3` |  | no theorem |
| `good/tutorial/130_quotLiftReduction.ndjson` | accepted | `53bbe560211b` |  | 4 |
| `good/tutorial/131_quotIndReduction.ndjson` | accepted | `b567639a3813` |  | 4 |
