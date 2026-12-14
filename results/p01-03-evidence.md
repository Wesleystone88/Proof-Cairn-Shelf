# Dated expectations for candidates P01 to P03

14 December 2026, Claude Code. **No run was made for this record.** It reports writing from before each run that was not cited when `AI-CAIRN.md` listed the three as candidates.

Each expectation is in a job file that relays Dot's report (the team's route: `noesis-lane/RULES.md`, Dot reports to Timmy and the reports become jobs). It is not Dot's own message. The job files are kept outside this repository, in the maintainer's `prompts/` folder, and are not in Git. Their dates rest on two records on the maintainer's machine: the file system's times and Claude Code's session record, which holds each file's text as it was read. **A reader of this repository alone cannot check the dates.**

## P01, now stone A12 · Archive versus mirror 40e56bab

| Record | Value |
|---|---|
| File | `prompts/CC-12-tonight.md` |
| Its sha256, 14 December | `8d8ceab4e0f28a1a84cbf358f0159c26d40b60282ce785692f1f3a4bd822f4ec` |
| Last written (file system) | 2026-12-04 10:51:35 EST |
| Shown in the session record | 2026-12-04 11:07:07 EST (entry `03d6d56e-39b7-4052-af7a-df46dc1c5dbc`) |
| Run started (`results/source-check.receipt.json`) | 2026-12-04 11:09:03 EST |

The expectation, word for word:

> Dot reports (4 December): every regular file of Alpöge's source archive (sha256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`), after stripping the top-level `lean/` folder, matches the Git tree of commit `40e56bab026552e089d7afcfeff08d2defb9c005` (tree `e517b335d21898fd2506ad538a1e1775c0aaa4e4`) of https://github.com/Deicyde/riemann-hypothesis by path, Git blob ID and executable bit: 175,190 files, none missing, extra or different;

> the listing from `git ls-tree -rz` at that commit has sha256 `0c8d5c4e9756e0586a349512ecf0eea67fda1f7af24686e1943d51c4e90f38e4`.

What the run found: 175,190 of 175,190 files matched by path, blob ID and executable bit; none missing, extra or different; tree `e517b335…`; listing sha256 `0c8d5c4e…`. Agrees with the expectation. `results/source-check.md`.

## P02, now stone A13 · Askianakis A01 declaration and aggregate crosswalk

| Record | Value |
|---|---|
| File | `prompts/CC-13-now.md` |
| Its sha256, 14 December | `234cb942c15d543006f0754a7b156201495756eee4c45b787d84be2c0f6a2a7d` |
| Last written (file system) | 2026-12-04 15:01:31 EST |
| Shown in the session record | 2026-12-04 18:28:05 EST (entry `9b1c7294-ce5b-4a73-a6a2-384957cf511c`) |
| Run started (`results/askianakis-crosswalk.receipt.json`) | 2026-12-04 18:47:12 EST |

The expectation, word for word:

> Dot reports that arXiv 2612.00887v1, Appendix B (pages 19–21), links each of its 58 operations to a Lean "producer" at Alpöge's commit `40e56bab`, and that the ledger `leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis` at commit `5368c189c53ad0b3e8dde49133a58ae754a31fa1`, file `data/operations.csv` (sha256 reported `61ef00a6…`), carries the same producers.

> (Dot names that one `Deduction.zeroFree_of_rpow_window`; check it,

> Note that the 58 rows are worked examples (Dot: 56 distinct ordered pairs), not a map of the whole proof.

What the run found: 58 of 58 paper links equal the ledger's producers; 56 distinct ordered pairs; the A01 producer anchor is `Deduction.zeroFree_of_rpow_window`. Agrees with the expectation. `results/askianakis-crosswalk.md`.

## P03, now stone A14 · Exact-name absence in both Sernau trees at 72fead10

| Record | Value |
|---|---|
| File | `prompts/CC-14-today.md` |
| Its sha256, 14 December | `fb246c7dc539bc6d9d57ed988fa695885700c3ec6c19b24a1ddb97f6c7531aad` |
| Last written (file system) | 2026-12-05 10:14:18 EST |
| Shown in the session record | 2026-12-05 15:51:29 EST (entry `ce8ef937-7b78-441f-b976-ae5868c20c19`) |
| Run started (`results/field-count-close.receipt.json`) | 2026-12-05 15:52:01 EST |

The expectation, word for word:

> Dot reports (5 December) that the exact name appears in neither edition. Before writing this section, rerun that check with our own commands: in a new folder `D:\grh-lean-check\`, fetch `https://github.com/lsernau/grh-lean.git` at `72fead102f663d5c7a407964a13dc0cf9d977207` (depth 1), and run `git grep -nF OpenLiteratureStatements` on `grh/` and on `grh-compact/` separately; record each exit code and the number of tracked files in each folder (Dot reports 818 and 807, both with no match).

What the run found: `grh/` 818 tracked files and `grh-compact/` 807, no matching line in either (exit 1 each), with a positive control. Agrees with the expectation. `results/field-count.md`.

## What this settles

All three had an expected result written down before the run, and each run agreed with it. They move to the stones as A12, A13 and A14, each dated by its own run (4, 4 and 5 December). Nothing was rerun, so no new stone is dated today. The sample-row comparison stays A04 and is not counted again in A13.
