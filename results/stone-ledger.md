Drafted by Codex (OpenAI), applied by Claude Code (Anthropic), 7 December 2026.

# C35 · Shelf findings ledger

**Human stones: 0 · AI stones: 11**  
Main-file locators use [the 7 December 2026 main snapshot](https://github.com/Wesleystone88/Proof-Cairn-Shelf/tree/4732b84da04d8112e24df5063ec42bc232cd6eed). For replay locators beginning with `snapshot-dec11/dot-replays/`, open [the pinned replay revision](https://github.com/Wesleystone88/Proof-Cairn-Shelf/tree/efe467dcb675989609ec1a371746c4df43706377) and follow the remaining path beginning with `results/`.

The unit of credit is a **documented comparison**. One review’s controls exercised in one recorded series earn one entry, including its exceptions. A report can contain both an AI-checked observation and a much larger unchecked interpretation. The first table separates them. Subsequent tables expose individual outcomes and repeated appearances without awarding credit for the same comparison twice. Counts of ordinary work are counts of ledger records, not mathematical theorems.

“Checked by” names a second lane where one is documented. A script or kernel run by the originating lane belongs in “how.” The team’s division of work is recorded at `CONTRIBUTORS.md:16–36` and `README.md:150–156`. Older ledgers sometimes give only a machine label or the contributor handle. “Shelf / Claude” is project-level attribution in those cases, not a claim to know the individual operator or model version. An independent kernel, another computer, a paper author’s published number and an independent human checker are different observations. The classification rule is in [STONES.md](../STONES.md#ai-stones-a-separate-cairn).

## Cross-lane and external findings

| Result | What it claims | Made by (lane, model maker) | Checked by | How | Evidence | Class |
| --- | --- | --- | --- | --- | --- | --- |
| A01 | Heavy-branch quotation and location checks. 154 of 155 exact pins agreed. Report line 168 gave a written range starting too late. The linked range and second PDF pin still held. | Dot (GPT, OpenAI) | Claude Code (Anthropic) | rerun with the expectation written first | results/heavy-branch-labels.md:5–12,466–485; tools/pin_check.py:265–274; results/heavy-branch-pins.json; results/heavy-branch-pins.receipt.json; results/heavy-branch-labels.receipt.json | AI stone |
| A02 | Open-step locator check. Eight Askianakis IDs and their reported statuses, three sampled JustRH markers, two Holtz page labels and the listed digests of files actually read. | Dot (GPT, OpenAI) | Claude Code (Anthropic) | rerun with the expectation written first | results/open-steps.md:5–17,33–36,62–89; tools/open_steps.py:88–103; results/open-steps.receipt.json:9,29,62; results/open-steps.json | AI stone |
| A03 | All 17 listed hashes for the statement sheet equal the files read. | Dot (GPT, OpenAI) | Claude Code (Anthropic) | rerun with the expectation written first | results/heavy-branch-statements.md:5–18,20–36; tools/statement_sheet.py:83–90; results/heavy-branch-statements.receipt.json:9,21,54 | AI stone |
| A04 | A01, A19 and G23 sample records. GitHub sample rows agree with the ledger. The arXiv samples agree on shared columns. | Dot (GPT, OpenAI) | Claude Code (Anthropic) | rerun with the expectation written first | results/askianakis-crosswalk.md:211–220; results/askianakis-crosswalk-2.md:226–231; results/askianakis-crosswalk.receipt.json:29–36,69; results/askianakis-crosswalk.json | AI stone |
| A05 | The scored locations on the readable Sernau spine, including the exact file for New.grh. Unscored roles, region sizes and mathematical equivalences are excluded. | Codex (OpenAI) | Claude Code (Anthropic) | rerun with the expectation written first | results/sernau-spine.md:3–5,101–133; results/sernau-spine.md:5,107–133 (dated run and row-level observations) | AI stone |
| A06 | Catalogue draft controls. Eight of ten new checks failed on the original draft. The report lists the issues and fixes individually. | Codex (OpenAI) | Claude Code (Anthropic) | rerun with the expectation written first | results/stage5-v0.md:3,60–73; tests/check_catalog.py:30; results/stage5-v0.md:62–73 (run record) | AI stone |
| A07 | Second review. Six MUST findings on catalogue, statement coverage and spine output reproduced within the limits of the controls. | Codex (OpenAI) | Claude Code (Anthropic) | rerun with the expectation written first | results/review2-fixes.md:3–24,26–39; results/review2-fixes.md:9–16 (per-control receipt) | AI stone |
| A08 | Third review. Six MUST findings reproduced on intake, module lookup, clause watch and axiom footprint. | Codex (OpenAI) | Claude Code (Anthropic) | rerun with the expectation written first | results/review3-fixes.md:3–18,20–41; results/review3-fixes.md:11–18 (branch and test per finding) | AI stone |
| A09 | Fact-audit spelling collision. A synthetic export reproduced Codex’s predicted join error. | Codex (OpenAI) | Claude Code (Anthropic) | rerun with the expectation written first | results/fact-audit.md:219–231; tests/check_fact_audit.py:2–10; results/fact-audit.md:221–231 (control and rerun); results/fact-audit-batch7.receipt.json (real-data follow-up) | AI stone |
| A10 | Bundle walker dropped leading-lambda domains and called unresolved flow an unused field. The synthetic control showed both defects. | Codex (OpenAI) | Claude Code (Anthropic) | rerun with the expectation written first | results/literature-bundles.md:118–124; tests/check_literature_bundles.py:2–14; results/literature-bundles.md:120 (control results); results/literature-bundles-batch7.receipt.json (real-data follow-up) | AI stone |
| A11 | Direct bundle walker. The exclusion set, projection receiver slot and leading-lambda domains had the three defects named by C20. | Codex (OpenAI) | Claude Code (Anthropic) | rerun with the expectation written first | results/literature-bundles.md:99–105,116; tests/check_literature_direct.py:2–9; results/literature-bundles.md:103–105 (control results); results/literature-bundles-direct-batch8.receipt.json (follow-up) | AI stone |
| P01 | Archive versus mirror 40e56bab. All 175,190 files matched by path, Git blob ID and executable bit. No executable files on either side. Missing evidence: Locate Dot’s original written all-files prediction or a dated run instruction recording the exact expected comparison before 11:09:03 EST on Dec 4. The frozen evidence establishes the prior report, but not the written expectation’s provenance at that time. | Dot (GPT, OpenAI) | Claude Code (Anthropic) | rerun; prior writing not located | results/source-check.md:3–4,12–21,27–32,41–47; results/anygeometry-pin.md:11–13,24–30; results/source-check.receipt.json:15,48; results/source-check-fetch.receipt.json; results/source-check.json | AI stone candidate |
| P02 | Askianakis A01 declaration and aggregate crosswalk. Claude Code reports 58/58 producer links and 56 distinct ordered pairs. Missing evidence: Locate the dated pre-run text of the A01 and aggregate expectations. The sample-cell check is A04. | Dot (GPT, OpenAI) | Claude Code (Anthropic) | rerun; prior writing not located | results/askianakis-crosswalk.md:5–8,20–24,211–230; results/askianakis-crosswalk.receipt.json:29–36,69 | AI stone candidate |
| P03 | Exact-name absence in both Sernau trees at 72fead10. The search recorded zero matching lines in each tree, with a positive control. Missing evidence: Locate the pre-run written two-edition expectation and the pin it specified. The frozen closeout recounts it after the run. | Dot (GPT, OpenAI) | Claude Code (Anthropic) | rerun; prior writing not located | results/field-count.md:79–96,144–146; results/field-count-close.receipt.json:12,45; results/field-count.md:84–96 | AI stone candidate |
| U01 | Puzzle replay A. NOT HELD. Two changed inputs, workbook.pdf and the Clay page, and one moved workbook anchor, Theorem 5.4.3 on page 44. | Dot (GPT, OpenAI) | Claude Code (Anthropic) | rerun with the expectation written first | snapshot-dec11/dot-replays/results/dot-replays-prereg.md:13–21; snapshot-dec11/dot-replays/results/dot-replays.md:9,14–34; snapshot-dec11/dot-replays/results/dot-replays-A.receipt.json:17–18 | unsettled |
| U02 | Atlas replay B. NOT HELD. The ordinary diff was nonempty. Claude Code reports that the sole difference was Windows CRLF. | Dot (GPT, OpenAI) | Claude Code (Anthropic) | rerun with the expectation written first | snapshot-dec11/dot-replays/results/dot-replays-prereg.md:25–38; snapshot-dec11/dot-replays/results/dot-replays.md:36–47; snapshot-dec11/dot-replays/results/dot-replays-B.receipt.json:17–18,43–46 | unsettled |
| E01 · Sutherland’s archive and fresh rebuild | Archive fingerprint, regenerated export and external provenance claims as reported. | Sutherland | none by Shelf | kernel or script run, as reported | results/source-check.md:49–58; results/anygeometry-pin.md:13,42 | others' machine check |
| E02 · Original Comparator and kernel checks | External Comparator acceptance and external tools’ acceptance of challenge declarations. Shelf repeated a statement comparison only. | Sutherland’s published checks | none by Shelf | kernel or script run, as reported | results/challenge-statement-check.md:3–5,28–39 | others' machine check |
| E03 · Shortened proof, earlier outside kernel checks | Shortened build, three axioms and six kernels reported in the cited earlier account. The later local E1–E4 have their own record. | Outside runs cited by Rubinstein | none by Shelf | kernel or script run, as reported | results/sernau-replication-prereg.md:5–12 | others' machine check |
| E04 · Meta-codex on Sernau | James’s readable-name check was disclosed after notification. His field tool ran on another tree. No human stone is claimed. | James / meta-codex | none by Shelf | kernel or script run, as reported | results/field-count.md:75–96,127–142 | others' machine check |
| E05 · Published axiom profile | Mathlib figures quoted for a different population. No rerun here. | Authors of The Axiom Profile of Mathlib | none by Shelf | kernel or script run, as reported | results/footprint-rh.md:43–51 | others' machine check |
| Outside field-count comparison | Closed without a comparison. The two counters used different trees. No numeric match or mismatch was declared. | Claude Code (Anthropic); James separately | none on a common input | none | results/field-count.md:73–85,127–146 | unsettled |

## Local reports and other recorded work

| Result | What it claims | Made by (lane, model maker) | Checked by | How | Evidence | Class |
| --- | --- | --- | --- | --- | --- | --- |
| anygeometry-pin | The archived True-valued anyGeometry and its place in the indexed declarations. Its reachability alone does not determine mathematical use. The full archive comparison is P01. | Claude Code (Anthropic) | none separately recorded | kernel or script run | results/anygeometry-pin.md:32–42,58–67 · 40e56bab026552e089d7afcfeff08d2defb9c005 | AI work, not a stone |
| arena-rehearsal | Both builders agreed on 237 Arena cases. The format refused two valid cases. Accepting an input into an index does not check its proof. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/arena-rehearsal.md:17–38 | AI work, not a stone |
| askianakis-crosswalk-2 | Post-C27 rerun yielded the same JSON fields. Neither reported placement defect occurred in these real inputs. | Claude Code (Anthropic) | Codex (OpenAI) (review only) | kernel or script run | results/askianakis-crosswalk-2.md:222–232 | AI work, not a stone |
| askianakis-crosswalk | Map of Appendix B anchors against 78 ledger records and the original spine. Seven anchors outside this cone represent five declarations. Sample checks and aggregate claims have different evidence (A04, P02). | Claude Code (Anthropic) | none separately recorded | kernel or script run | results/askianakis-crosswalk.md:8–24,226–238 | AI work, not a stone |
| background-load | All 218 listed files have a reached declaration on the readable edition. The revised join returned byte-identical output. The export has five roots. | Claude Code (Anthropic) | none separately recorded | kernel or script run | results/background-load.md:5–15,291–293 | AI work, not a stone |
| challenge-statement-check | Expectations (a)–(c) held. All 2,448 RH reading-list entries matched. Expectation (d) did not hold for the remaining targets under strict fingerprints. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/challenge-statement-check.md:7–16,28–39 | AI work, not a stone |
| clause-watch-rehearsal-rerun | Post-fix rerun retained the previous verdict and counts. No fresh prediction. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/clause-watch-rehearsal-rerun.md:3–10,24–35 | AI work, not a stone |
| clause-watch-rehearsal | Cross-export strict comparison missed its expectation. Of 9,223 shared declarations, 1,861 fingerprints differed. Binder details appear in the analysis. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/clause-watch-rehearsal.md:3–12,39–49 · 03436f9 | AI work, not a stone |
| compute-backfill | Time ledger from partial logs. The corrected 88,394 seconds sum mixes durations, windows and an allowance. Energy is an estimate. | Claude Code (Anthropic) | Codex (OpenAI) (review only) | read-only review / compilation of run records | results/compute-backfill.md:5–26,128–131 | AI work, not a stone |
| corgk-reading-list-statement | Generated dependency list for the statement CorGK, 3,335 declarations. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/corgk-reading-list-statement.md:1–10 | AI work, not a stone |
| corgk-reading-list-theorem | Generated statement reading list for the theorem corGK, 3,337 declarations. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/corgk-reading-list-theorem.md:1–10 | AI work, not a stone |
| corgk | The export reaches corGK. Its conclusion CorGK requires PropGK. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/corgk.md:3–17 | AI work, not a stone |
| cross-machine-s2 | S2 canonical answers match across the recorded machines. The same operator made the runs. | Shelf / Claude (Anthropic), under Timmy’s direction | same Claude operator | kernel or script run | results/cross-machine-s2.md:3–6,22–40 | AI work, not a stone |
| cuts-leanchecker | Lean’s default kernel accepted all six small cuts. Doctored controls were refused. No RH headline cut received this check. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/cuts-leanchecker.md:3–11,31–41 · 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9 | AI work, not a stone |
| fact-audit | E1 NOT HELD. There are 640 to 672 export declarations under the chosen Fact-type-head count. The source instance count is a different quantity. | Claude Code (Anthropic) | none separately recorded | kernel or script run | results/fact-audit.md:3–10,221–231 · 4b977c6 | AI work, not a stone |
| field-count-2 | No registered count moved after C24. All four reads are applied. The new bare/applied columns were descriptive. | Claude Code (Anthropic) | Codex (OpenAI) (review only) | kernel or script run | results/field-count-2.md:65–76 | AI work, not a stone |
| field-count | Direct field-reading declaration counts 2, 1 and 1, with zero eliminator users. The outside comparison was closed without a matched pair. | Claude Code (Anthropic) | none separately recorded | kernel or script run | results/field-count.md:17–35,52–69 | AI work, not a stone |
| fingerprint-binder-blind | Binder-blind comparison removes a known strict-fingerprint distinction. The report calls this a post-hoc investigation. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/fingerprint-binder-blind.md:3–13 | AI work, not a stone |
| footprint-rh | RH and rhOfAll reach Classical.choice, Quot.sound and propext. The type-only correction and stale TSV rows are recorded. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/footprint-rh.md:5–18,67–73 · 42c1136 | AI work, not a stone |
| heavy-branch-labels | Spine region placements and literature pointers. The checker did not repeat Dot’s offshoot selection or decide whether the labels are mathematically right (quotation check A01). | Claude Code (Anthropic) | none separately recorded | kernel or script run | results/heavy-branch-labels.md:5–16,470–485 | AI work, not a stone |
| heavy-branch-statements | Eleven restatements beside Lean text, and three handoffs. Claude Code located the handoff lines. Mathematical readings received no qualifying rerun (digest check A03). | Dot (OpenAI), sheet by Claude Code (Anthropic) | Codex (OpenAI) (review only) | kernel or script run | results/heavy-branch-statements.md:1–14,38–54 | AI work, not a stone |
| ladder-cut | Three Ladder cuts checked for indexing, strict nanoda acceptance, per-declaration identity and cutting again. Whole-export strict baseline refused as specified in the kernel section. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/ladder-cut.md:5–14,29–36,53–70 | AI work, not a stone |
| literature-bundles | Original E1/E2 NOT HELD (176 and 8). The post-hoc direct-access count is four of 195. The bounded synthetic defect checks are A10 and A11. | Claude Code (Anthropic) | none separately recorded | kernel or script run | results/literature-bundles.md:3–23,82–105,118–124 · da68d46 | AI work, not a stone |
| module-split-ladder | Lean module lookup on the Ladder. The file has 66,051 rows. Scope is the compiled Ladder environment. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/module-split-ladder.md:3–22,43–47 | AI work, not a stone |
| mvp-history | The original T10 failed on a deleted backing page. A later run recorded 24/24 after the fix. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/mvp-history.md:5–19 | AI work, not a stone |
| mvp-results-pc | Machine `timmy-pc-vm`. 24 of 24 passed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/mvp-results-pc.md:3–11 | AI work, not a stone |
| mvp-results-windows-2 | Machine `timmy-pc-windows`. 24 of 24 passed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/mvp-results-windows-2.md:3–11 | AI work, not a stone |
| mvp-results-windows | Machine `timmy-pc-windows`. 24 of 24 passed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/mvp-results-windows.md:3–11 | AI work, not a stone |
| mvp-results | Machine `cloud-workspace`. 24 of 24 passed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/mvp-results.md:3–11 | AI work, not a stone |
| names-speed | On the measured RH sample Codex’s patch slowed bulk and single lookups. No ambiguous constant spelling was found. Timings do not establish returned-ID correctness. | Codex (OpenAI), patch; Claude Code (Anthropic), timings | Codex (OpenAI) (review only) | kernel or script run | results/names-speed.md:3–13,36–52 | AI work, not a stone |
| open-steps | The 21 JustRH hypotheses were transcribed. The total was not recounted. Two Lean placeholders are pointers only. The three checked markers and other locator checks are A02. | Claude Code (Anthropic) | none separately recorded | kernel or script run | results/open-steps.md:30–36,62–80 | AI work, not a stone |
| overnight-2026-11-29 | Nightly status of the reductor, suite failure, skipped Linux dry run and export cut. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | read-only review / compilation of run records | results/overnight-2026-11-29.md:5–15 | AI work, not a stone |
| overnight-2026-11-30 | Nightly status of source inventory, five-root count, Arena, reading list, route and related jobs. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | read-only review / compilation of run records | results/overnight-2026-11-30.md:5–19 | AI work, not a stone |
| pathfinder-ladder | The named Ladder dependencies, hop lengths, direct edges and fixture walks matched the recorded key. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/pathfinder-ladder.md:7–22 | AI work, not a stone |
| readable-routes-examples | Folding compiler helper names shortens example routes. The examples were selected for having something to fold. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/readable-routes-examples.md:3–30 | AI work, not a stone |
| reading-list-fingerprints | The portable list fingerprint and declaration hashes survived renumbering on the Ladder. Codex read the code only. | Shelf / Claude (Anthropic), under Timmy’s direction | Codex (OpenAI) (review only) | kernel or script run | results/reading-list-fingerprints.md:3–20,33–39 | AI work, not a stone |
| reading-list-rh | 2,448 declarations in the RH statement reading list under the tool’s rules. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/reading-list-rh.md:3–24 | AI work, not a stone |
| release-v0.2.0-notes | Draft release inventory repeats the index, cuts, test and catalogue reports. No release or tag at the stated date. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | read-only review / compilation of run records | results/release-v0.2.0-notes.md:3–7,15–24 | AI work, not a stone |
| review2-fixes | The follow-up suite had 18/19 steps, with a stale Microscope data fingerprint. The original defect reproductions are A07. | Claude Code (Anthropic) | Codex (OpenAI) (review only) | kernel or script run | results/review2-fixes.md:26–45 | AI work, not a stone |
| review3-fixes | Post-fix checks and limitations. The causal clause-watch question and nonempty-theorem comparison remained open. Initial control outcomes are A08. | Claude Code (Anthropic) | Codex (OpenAI) (review only) | kernel or script run | results/review3-fixes.md:20–41 | AI work, not a stone |
| rh-inner-cut | Three interior RH theorems produced small cuts with the recorded index, nanoda, hash and idempotence checks. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/rh-inner-cut.md:3–15,27–36 · bcb2cf0 | AI work, not a stone |
| rh-source-count | Sparse checkout contains about 4.7% of release Lean files. It cannot answer a whole-release search. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/rh-source-count.md:3–14,46–52 | AI work, not a stone |
| sernau-check | Readable edition E1–E4 held as recorded. Leanchecker and nanoda outcomes are local machine evidence. The nanoda pretty-printer error and unrun challenge kernel remain in the record. | Claude Code (Anthropic) | none separately recorded | kernel or script run | results/sernau-check.md:3–12,35–45,66–69 · 72fead102f663d5c7a407964a13dc0cf9d977207 | AI work, not a stone |
| sernau-spine | Descriptive readable-edition spine, regions and modules. The separate prospective comparison is A05. | Claude Code (Anthropic) | none separately recorded | kernel or script run | results/sernau-spine.md:3–15,46–66 | AI work, not a stone |
| spine-ladder | Ladder dominator tree and per-declaration deletion comparison. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/spine-ladder.md:3–15 | AI work, not a stone |
| spine-rh-below | Saved tree breakdown below rhOfAll. Only the three named nested regions had deletion checks. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/spine-rh-below.md:3–19 | AI work, not a stone |
| spine-rh-record | Registered RH spine expectations held. rhOfAll has 1,417,175 descendants including itself in the region convention. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/spine-rh-record.md:7–25,42–56 | AI work, not a stone |
| spine-rh | The generated RH spine lists 1,468,389 descendants, 30,348 children of the top, and depth 50. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/spine-rh.md:3–11 | AI work, not a stone |
| stage2-results-pc | Machine `timmy-pc-vm`. 7 of 7 as pre-registered | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage2-results-pc.md:3–10 | AI work, not a stone |
| stage2-results-windows-2 | Machine `timmy-pc-windows`. 7 of 7 as pre-registered | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage2-results-windows-2.md:3–10 | AI work, not a stone |
| stage2-results-windows | Machine `timmy-pc-windows`. 7 of 7 as pre-registered | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage2-results-windows.md:3–10 | AI work, not a stone |
| stage2-results | Machine `cloud-workspace`. 7 of 7 as pre-registered | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage2-results.md:3–10 | AI work, not a stone |
| stage3-results-pc | Machine `timmy-pc-vm`. 13 of 13 passed, 0 skipped, 0 failed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage3-results-pc.md:3–10 | AI work, not a stone |
| stage3-results-windows-2 | Machine `timmy-pc-windows`. 13 of 13 passed, 0 skipped, 0 failed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage3-results-windows-2.md:3–10 | AI work, not a stone |
| stage3-results-windows | Machine `timmy-pc-windows`. 13 of 13 passed, 0 skipped, 0 failed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage3-results-windows.md:3–10 | AI work, not a stone |
| stage3-results | Machine `cloud-workspace`. 13 of 13 passed, 0 skipped, 0 failed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage3-results.md:3–10 | AI work, not a stone |
| stage3-rh | RH survey, duplicate-ID mismatch and field-opening receipts. The later order check addresses the mismatch. | timmy (recorded runner), Claude-assisted Shelf | none separately recorded | kernel or script run | results/stage3-rh.md:3–17 | AI work, not a stone |
| stage3b-order | Order and defined-before-use census on the original export. No forward references. | timmy (recorded runner), Claude-assisted Shelf | none separately recorded | kernel or script run | results/stage3b-order.md:3–18 | AI work, not a stone |
| stage3b-results-pc | Machine `timmy-pc-vm`. 7 of 7 passed, 0 skipped, 0 failed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage3b-results-pc.md:3–11 | AI work, not a stone |
| stage3b-results-windows | Machine `timmy-pc-windows`. 7 of 7 passed, 0 skipped, 0 failed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage3b-results-windows.md:3–11 | AI work, not a stone |
| stage3b-results | Machine `cloud-workspace`. 7 of 7 passed, 0 skipped, 0 failed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage3b-results.md:3–11 | AI work, not a stone |
| stage4-compiled-notes | C and Python builder cross-checks on fixtures. The first discrepancy table was superseded by erratum 1. Same Claude session. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage4-compiled-notes.md:3–8,35–55 | AI work, not a stone |
| stage4-compiled-real | Compiled builder compared the real export’s index to the reference builder and checked files against its manifest. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage4-compiled-real.md:3–19 | AI work, not a stone |
| stage4-costmap | Timing profile on the first 50 pages of the export. It is a sample. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage4-costmap.md:3–16 | AI work, not a stone |
| stage4-cut-export | The RH reachable cut is the prefix through the headline declaration. No kernel checked that cut. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage4-cut-export.md:3–12,29–48 | AI work, not a stone |
| stage4-five-roots | The prewritten five-root constant prediction matched 1,484,729. Rubinstein’s published number was known before the run. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage4-five-roots.md:3–18 · 808f582 | AI work, not a stone |
| stage4-real | Reference index’s registered checks held, including recovery of the original export bytes. | timmy (recorded runner), Claude-assisted Shelf | none separately recorded | kernel or script run | results/stage4-real.md:3–16 | AI work, not a stone |
| stage4-reductor-first | Predicted axiom set held. Only 28 declaration lines were unreachable. The sweep comparison took two passes. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage4-reductor-first.md:3–23,84–88 | AI work, not a stone |
| stage4-results-windows | Machine `timmy-pc-windows`. 10 of 10 passed, 0 skipped, 0 failed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage4-results-windows.md:3–10 | AI work, not a stone |
| stage4-results | Machine `cloud-vm`. 9 of 9 passed, 0 skipped, 0 failed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/stage4-results.md:3–10 | AI work, not a stone |
| stage5-v0 | Two shelves and 16 catalogue items. Four expectations held and two did not. Historical credit rules and later cut levels are preserved. | Claude Code (Anthropic) | none separately recorded | kernel or script run | results/stage5-v0.md:3–26,93–107 | AI work, not a stone |
| weil-neighbourhood | Text-name inventory matched against exported dependencies. A missing source spelling has limited meaning. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/weil-neighbourhood.md:3–12,23–28 | AI work, not a stone |
| logs/overnight-log | Nightly status of the reductor, suite failure, skipped Linux dry run and export cut. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | read-only review / compilation of run records | results/logs/overnight-log.md:3–17 | AI work, not a stone |
| logs/overnight-mvp-results | Machine `timmy-pc-windows`. 24 of 24 passed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/logs/overnight-mvp-results.md:3–11 | AI work, not a stone |
| logs/overnight-stage2-results | Machine `timmy-pc-windows`. 7 of 7 as pre-registered | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/logs/overnight-stage2-results.md:3–10 | AI work, not a stone |
| logs/overnight-stage3-results | Machine `timmy-pc-windows`. 13 of 13 passed, 0 skipped, 0 failed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/logs/overnight-stage3-results.md:3–10 | AI work, not a stone |
| logs/overnight-stage3b-results | Machine `timmy-pc-windows`. 7 of 7 passed, 0 skipped, 0 failed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/logs/overnight-stage3b-results.md:3–11 | AI work, not a stone |
| logs/overnight-stage4-results | Machine `timmy-pc-windows`. 10 of 10 passed, 0 skipped, 0 failed | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | kernel or script run | results/logs/overnight-stage4-results.md:3–10 | AI work, not a stone |
| logs/overnight2-log | Nightly status of source inventory, five-root count, Arena, reading list, route and related jobs. | Shelf / Claude (Anthropic), under Timmy’s direction | none separately recorded | read-only review / compilation of run records | results/logs/overnight2-log.md:3–17 | AI work, not a stone |
| sernau-build/MANIFEST | Inventory and digests of retained build evidence and scripts. Large exports stayed outside the frozen repository. | Claude Code (Anthropic) | none separately recorded | read-only review / compilation of run records | results/sernau-build/MANIFEST.md:3–16,42–44 | AI work, not a stone |
| Proof Microscope acceptance | The report attributes the page and contract to Codex, and the builder, modifications, tests and report to Claude Code. README reports 15/15 on the Ladder. This is a first implementation and acceptance suite, not a rerun of a numerical finding by Codex. | Codex (OpenAI) and Claude Code (Anthropic) | none separately recorded | kernel or script run | README.md:93,152–156; samples/proof-microscope/REPORT.md:3–18 | AI work, not a stone |
| Blind commitments | 45 commitments awaiting an outsider. No blind answer or reveal is reported. | Shelf / Claude (Anthropic) | none | none | README.md:98–99; CONTRIBUTORS.md:5–8; OUTSIDER.md:24–32 | AI work, not a stone |
| Odd Ladder fingerprint | Windows, Lean 4.33.1, 27 theorems, 106 moves, zero using an axiom. Reference fingerprint de446933…4a89; no second-person credit recorded. | Shelf / Claude (Anthropic), Timmy’s machine | none separately recorded | kernel or script run | STONES.md:33–55; CONTRIBUTORS.md:5–8 | AI work, not a stone |

## Individual outcomes in the run records

These lines give the component findings of the corresponding record above. The original names, expectations, exceptions and outcomes govern. For the repeatedly issued fixture suites the table gives the canonical run’s cases; the dated reports above give the other machines’ actual suite outcomes.

| Run record | Individual finding | Reported outcome | Evidence |
| --- | --- | --- | --- |
| mvp-results | T01 Duplicate bytes | **PASS** | results/mvp-results.md:25 |
| mvp-results | T02 One-byte change | **PASS** | results/mvp-results.md:26 |
| mvp-results | T03 Retrieve | **PASS** | results/mvp-results.md:27 |
| mvp-results | T04 Repeat execution | **PASS** | results/mvp-results.md:28 |
| mvp-results | T05 Ordered/repeated inputs | **PASS** | results/mvp-results.md:29 |
| mvp-results | T06 Conflicting answers | **PASS** | results/mvp-results.md:30 |
| mvp-results | T07 Incorrect result (S3) | **PASS** | results/mvp-results.md:31 |
| mvp-results | T08 Recursive check | **PASS** | results/mvp-results.md:32 |
| mvp-results | T09 Reuse (S1) | **PASS** | results/mvp-results.md:33 |
| mvp-results | T10 Missing reference | **PASS** | results/mvp-results.md:34 |
| mvp-results | T11 Unchanged output | **PASS** | results/mvp-results.md:35 |
| mvp-results | T12 Interrupted execution | **PASS** | results/mvp-results.md:36 |
| mvp-results | T13 False provenance | **PASS** | results/mvp-results.md:37 |
| mvp-results | T14 Two local shelves | **PASS** | results/mvp-results.md:38 |
| mvp-results | T15 Repeated import | **PASS** | results/mvp-results.md:39 |
| mvp-results | T16 Failed controls | **PASS** | results/mvp-results.md:40 |
| mvp-results | T17 Receipt scope (S2) | **PASS** | results/mvp-results.md:41 |
| mvp-results | T18 Absence comparison (S2) | **PASS** | results/mvp-results.md:42 |
| mvp-results | T19 Context mismatch | **PASS** | results/mvp-results.md:43 |
| mvp-results | T20 Causal links | **PASS** | results/mvp-results.md:44 |
| mvp-results | X01 Canonical form | **PASS** | results/mvp-results.md:45 |
| mvp-results | X02 Untrusted tool | **PASS** | results/mvp-results.md:46 |
| mvp-results | X03 Page fingerprints | **PASS** | results/mvp-results.md:47 |
| mvp-results | X04 Frozen fixtures | **PASS** | results/mvp-results.md:48 |
| stage2-results | E1 Receipts for field a | **AS EXPECTED** | results/stage2-results.md:23 |
| stage2-results | E2 Forged receipts rejected | **AS EXPECTED** | results/stage2-results.md:24 |
| stage2-results | E3 Absence: field c | **AS EXPECTED** | results/stage2-results.md:25 |
| stage2-results | E4 Other export: field c | **AS EXPECTED** | results/stage2-results.md:26 |
| stage2-results | E5 Agrees with export-audit | **AS EXPECTED** | results/stage2-results.md:27 |
| stage2-results | E6 Duplicate-id forgery | **AS EXPECTED** | results/stage2-results.md:28 |
| stage2-results | E7 No-id-twice check | **AS EXPECTED** | results/stage2-results.md:29 |
| stage3-results | F1 Synthetic export: answers vs truth | **PASS** | results/stage3-results.md:28 |
| stage3-results | F2 Own rule | **PASS** | results/stage3-results.md:29 |
| stage3-results | F3 Agrees with the stage-2 tool | **PASS** | results/stage3-results.md:30 |
| stage3-results | F4 Agrees with export-audit | **PASS** | results/stage3-results.md:31 |
| stage3-results | F5 Forged receipts rejected | **PASS** | results/stage3-results.md:32 |
| stage3-results | F6 Ingest is reproducible | **PASS** | results/stage3-results.md:33 |
| stage3-results | F7 Damaged page caught | **PASS** | results/stage3-results.md:34 |
| stage3-results | F8 No id twice, two tools | **PASS** | results/stage3-results.md:35 |
| stage3-results | F9 Salted commitments | **PASS** | results/stage3-results.md:36 |
| stage3-results | F10 Batch runs and status | **PASS** | results/stage3-results.md:37 |
| stage3-results | F11 Structure fields | **PASS** | results/stage3-results.md:38 |
| stage3-results | F12 Untrusted tool refused | **PASS** | results/stage3-results.md:39 |
| stage3-results | F13 Serious-test rehearsal | **PASS** | results/stage3-results.md:40 |
| stage3b-results | G1 Numbering from 0 (the fix) | **PASS** | results/stage3b-results.md:30 |
| stage3b-results | G2 Clean export, two tools | **PASS** | results/stage3b-results.md:31 |
| stage3b-results | G3 Forward references found | **PASS** | results/stage3b-results.md:32 |
| stage3b-results | G4 Swapped lines | **PASS** | results/stage3b-results.md:33 |
| stage3b-results | G5 mdata and unknown keys | **PASS** | results/stage3b-results.md:34 |
| stage3b-results | G6 Real lean4export output | **PASS** | results/stage3b-results.md:35 |
| stage3b-results | G7 order_test.py rehearsal | **PASS** | results/stage3b-results.md:36 |
| stage4-results | H1 Spec frozen | **PASS** | results/stage4-results.md:28 |
| stage4-results | H2 Lossless rebuild | **PASS** | results/stage4-results.md:29 |
| stage4-results | H3 Same bytes every way | **PASS** | results/stage4-results.md:30 |
| stage4-results | H4 Field answers | **PASS** | results/stage4-results.md:31 |
| stage4-results | H5 Survey | **PASS** | results/stage4-results.md:32 |
| stage4-results | H6 Line positions | **PASS** | results/stage4-results.md:33 |
| stage4-results | H7 Refusals | **PASS** | results/stage4-results.md:34 |
| stage4-results | H8 Exceptions keep it exact | **PASS** | results/stage4-results.md:35 |
| stage4-results | H9 Tampering caught | **PASS** | results/stage4-results.md:36 |
| stage3-rh | survey | MATCH | results/stage3-rh.md:15 |
| stage3-rh | duplicate_ids | MISMATCH | results/stage3-rh.md:16 |
| stage3-rh | field_openings TiedDataSAlt.host | MATCH | results/stage3-rh.md:17 |
| stage3-rh | field_openings TiedDataSAlt.#1 | MATCH | results/stage3-rh.md:18 |
| stage3-rh | field_openings TiedDataSAlt.cols | MATCH | results/stage3-rh.md:19 |
| stage3-rh | field_openings TiedDataSAlt.full | MATCH | results/stage3-rh.md:20 |
| stage3-rh | field_openings TiedDataSAlt.#4 | MATCH | results/stage3-rh.md:21 |
| stage3-rh | field_openings TiedDataSAlt.provA | MATCH | results/stage3-rh.md:22 |
| stage3-rh | field_openings TiedDataSAlt.theta | MATCH | results/stage3-rh.md:23 |
| stage3-rh | field_openings TiedDataSAlt.twIn | MATCH | results/stage3-rh.md:24 |
| stage3-rh | field_openings TiedDataSAlt.n | MATCH | results/stage3-rh.md:25 |
| stage3-rh | field_openings TiedDataSAlt.#9 | MATCH | results/stage3-rh.md:26 |
| stage3-rh | field_openings TiedDataSAlt.thetaChr | MATCH | results/stage3-rh.md:27 |
| stage3-rh | field_openings TiedDataSAlt.chrVal | MATCH | results/stage3-rh.md:28 |
| stage3-rh | field_openings TiedDataSAlt.chrDt | MATCH | results/stage3-rh.md:29 |
| stage3-rh | field_openings TiedDataSAlt.#13 | MATCH | results/stage3-rh.md:30 |
| stage3-rh | field_openings TiedDataSAlt.#14 | MATCH | results/stage3-rh.md:31 |
| stage3-rh | field_openings TiedDataSAlt.chrPsi | MATCH | results/stage3-rh.md:32 |
| stage3-rh | field_openings TiedDataSAlt.#16 | MATCH | results/stage3-rh.md:33 |
| stage3-rh | field_openings TiedDataSAlt.what₂ | MATCH | results/stage3-rh.md:34 |
| stage3-rh | field_openings TiedDataSAlt.inK | MATCH | results/stage3-rh.md:35 |
| stage3-rh | field_openings TiedDataSAlt.geo | MATCH | results/stage3-rh.md:36 |
| stage3-rh | field_openings TiedDataSAlt.tw | MATCH | results/stage3-rh.md:37 |
| stage3-rh | field_openings TiedDataSAlt.#21 | MATCH | results/stage3-rh.md:38 |
| stage3-rh | field_openings TiedDataSAlt.g | MATCH | results/stage3-rh.md:39 |
| stage3-rh | field_openings TiedDataSAlt.#23 | MATCH | results/stage3-rh.md:40 |
| stage3-rh | field_openings TiedDataSAlt.#24 | MATCH | results/stage3-rh.md:41 |
| stage3-rh | field_openings DivT.Qp | MATCH | results/stage3-rh.md:42 |
| stage3-rh | field_openings DivT.chr | MATCH | results/stage3-rh.md:43 |
| stage3-rh | field_openings DivT.loc | MATCH | results/stage3-rh.md:44 |
| stage3-rh | field_openings DivT.inK | MATCH | results/stage3-rh.md:45 |
| stage3-rh | field_openings DivT.geo | MATCH | results/stage3-rh.md:46 |
| stage3-rh | field_openings OAt.geo | MATCH | results/stage3-rh.md:47 |
| stage3-rh | field_openings OAt.lam | MATCH | results/stage3-rh.md:48 |
| stage3-rh | struct_fields GlobalTheory.Mem.Top.Bl.SpectralDataCompatible | RECORDED | results/stage3-rh.md:49 |
| stage3-rh | struct_fields Formalism.L2.JointsSAlt | RECORDED | results/stage3-rh.md:50 |
| stage3-rh | struct_fields Formalism.L2.HostDatumWithTies | RECORDED | results/stage3-rh.md:51 |
| stage3-rh | struct_fields GlobalTheory.Mem.Top.Bl.BundleWitness | RECORDED | results/stage3-rh.md:52 |
| stage3-rh | struct_fields GlobalTheory.MiTop.BottomData.Pin | RECORDED | results/stage3-rh.md:53 |
| stage5-v0 | `catalog.py check` prints no CORRUPT; every item whose file is on the PC prints OK | **HELD** | results/stage5-v0.md:17 |
| stage5-v0 | RH fingerprints equal the published ones | **HELD** | results/stage5-v0.md:18 |
| stage5-v0 | Building twice gives byte-identical `CATALOG.json` and `CATALOG.md` | **HELD** | results/stage5-v0.md:19 |
| stage5-v0 | Every cut's `derived_from.piece` is an export on its shelf | **HELD** | results/stage5-v0.md:20 |
| stage5-v0 | The cairn page lists only stones with a check and shows the rest as waiting; "today that is most things" | **NOT HELD** | results/stage5-v0.md:21 |
| stage5-v0 | The full suite passes, and no published file has moved or changed | **NOT HELD** as written | results/stage5-v0.md:22 |
| sernau-check | E1 `lake build` finishes with no error and no `sorry` warning | **HELD** | results/sernau-check.md:9 |
| sernau-check | E2 each of the five theorems of `src/Main.lean` depends only on `propext`, `Classical.choice`, `Quot.sound` | **HELD** | results/sernau-check.md:10 |
| sernau-check | E3 the export is accepted by Lean's `leanchecker --from-export` and by nanoda | **HELD** (nanoda also printed one pretty-printer error, see below) | results/sernau-check.md:11 |
| sernau-check | E4 every definition behind `riemannHypothesis` is identical (strict fingerprint) between the proof export and an export of `Challenge.lean` in the same environment | **HELD** | results/sernau-check.md:12 |
| challenge-statement-check | (a) Both builders index the challenge export with the same fingerprint | **HELD** (`56efa7804ee4…`) | results/challenge-statement-check.md:11 |
| challenge-statement-check | (b) `riemannHypothesis`'s reading list is the same set of names in both exports | **HELD** (2,448) | results/challenge-statement-check.md:12 |
| challenge-statement-check | (c) Every one has the same portable hash, and so does the theorem's statement | **HELD** | results/challenge-statement-check.md:13 |
| challenge-statement-check | (d) The same for the other four theorems | **NOT HELD**: one definition differs for three of them; `riemannZeta_eq_zero_re` matches | results/challenge-statement-check.md:14 |
| ladder-cut | (a) both builders index it, every file identical | PASS / PASS / PASS | results/ladder-cut.md:33 |
| ladder-cut | (b) nanoda accepts it, strict | PASS (600 constants) / PASS (574 constants) / PASS (587 constants) | results/ladder-cut.md:34 |
| ladder-cut | (c) same portable hash as the original, every kept declaration | PASS (477) / PASS (454) / PASS (463) | results/ladder-cut.md:35 |
| ladder-cut | (d) cutting the cut again gives the same bytes | PASS / PASS / PASS | results/ladder-cut.md:36 |
| rh-inner-cut | (a) both builders index it, every file identical | PASS / PASS / PASS | results/rh-inner-cut.md:31 |
| rh-inner-cut | (b) nanoda accepts it, strict | PASS (3,099 constants) / PASS (11,283 constants) / PASS (16,252 constants) | results/rh-inner-cut.md:32 |
| rh-inner-cut | (c) same portable hash as the original, every kept declaration | PASS (2,762) / PASS (10,412) / PASS (15,119) | results/rh-inner-cut.md:33 |
| rh-inner-cut | (d) cutting the cut again gives the same bytes | PASS / PASS / PASS | results/rh-inner-cut.md:34 |
| pathfinder-ladder | needed and not-needed Ladder theorems equal the key | **PASS** · 15 needed, 11 not needed | results/pathfinder-ladder.md:14 |
| pathfinder-ladder | route lengths equal the key's hops | **PASS** · maximum 4; wrong: none | results/pathfinder-ladder.md:15 |
| pathfinder-ladder | every hop of every route is in Lean's uses lists | **PASS** · 43 hops checked; not listed: none | results/pathfinder-ladder.md:16 |
| pathfinder-ladder | nothing used is missing from the export | **PASS** · 0 | results/pathfinder-ladder.md:17 |
| pathfinder-ladder | fixture euclid: equals a walk of the export's text | **PASS** · 210 tops, 926 routes; wrong: none | results/pathfinder-ladder.md:18 |
| pathfinder-ladder | fixture two_plus_three: equals a walk of the export's text | **PASS** · 25 tops, 21 routes; wrong: none | results/pathfinder-ladder.md:19 |
| pathfinder-ladder | fixture synthetic seed 7: equals a walk of the export's text | **PASS** · 154 tops, 188 routes; wrong: none | results/pathfinder-ladder.md:20 |
| pathfinder-ladder | fixture synthetic seed 11: equals a walk of the export's text | **PASS** · 152 tops, 238 routes; wrong: none | results/pathfinder-ladder.md:21 |
| pathfinder-ladder | fixture synthetic seed 23: equals a walk of the export's text | **PASS** · 218 tops, 291 routes; wrong: none | results/pathfinder-ladder.md:22 |
| review2-fixes | Catalogue 1: a repeated identical check earns repeated stones | reproduced: counted twice | results/review2-fixes.md:11 |
| review2-fixes | Catalogue 2: an index with an empty file list reads OK | reproduced | results/review2-fixes.md:12 |
| review2-fixes | Statement check 1: targets are compared one way only | reproduced: silent one way, a crash the other | results/review2-fixes.md:13 |
| review2-fixes | Statement check 2: the concrete control | 4 reproduced (an unresolved name was ignored); 2 and 3 already passed | results/review2-fixes.md:14 |
| review2-fixes | Spine 1: reports are written before the checks finish | reproduced | results/review2-fixes.md:15 |
| review2-fixes | Spine 2: the regression input | the reader took a repeated record and a trailing byte; the diamond and the removed edge already passed | results/review2-fixes.md:16 |
| review3-fixes | Intake 1: duplicate manifest rows | reproduced: the runner stored the last row and passed | results/review3-fixes.md:13 |
| review3-fixes | Intake 2: a refusal must come from the named record | reproduced: the row for `reported.json` still passed | results/review3-fixes.md:14 |
| review3-fixes | Module 1: names that print alike | reproduced both: rows written, exit 0 | results/review3-fixes.md:15 |
| review3-fixes | Clause watch 1: both full forms | reproduced: hashes differed, forms were identical, cut short with `...`, no flag | results/review3-fixes.md:16 |
| review3-fixes | Clause watch 2: a collision on one shelf | reproduced: the name was not listed | results/review3-fixes.md:17 |
| review3-fixes | Footprint: type-only set of an axiom | reproduced: `statement(A)` was `{A}` and `statement(h)` `{A, h}` | results/review3-fixes.md:18 |
| literature-bundles | E1. Literature theorems 195 | **NOT HELD** | results/literature-bundles.md:9 |
| literature-bundles | E2. Of them, using a field of the bundle 4 | **NOT HELD** | results/literature-bundles.md:10 |
| sernau-spine | 11: row 0, `rhOfAll` (Strong) | place supported, both parts | results/sernau-spine.md:109 |
| sernau-spine | 12: row 1, `allChi` (Strong) | exact | results/sernau-spine.md:110 |
| sernau-spine | 13: row 2, `everyCharacter` (Strong for scope) | place supported | results/sernau-spine.md:111 |
| sernau-spine | 14: row 3, `everyCharacter_of_row` (Weak) | place supported; the wrapper's correspondence not scored | results/sernau-spine.md:112 |
| sernau-spine | 15: row 4, `…_of_vWin` (Weak) | place supported; `vWin` not scored | results/sernau-spine.md:113 |
| sernau-spine | 16: row 5, `…theta_integrals_local_matching` (Strong for the ingredient) | place supported | results/sernau-spine.md:114 |
| sernau-spine | 17: row 6, definite side (Weak) | place supported; whether they play the closed-bound role not scored | results/sernau-spine.md:115 |
| sernau-spine | 25: delta's largest child (Strong for the local input) | place supported | results/sernau-spine.md:116 |
| sernau-spine | 34: `galoisLocalGlobalStrong_recParameter` (Strong for topic) | place supported | results/sernau-spine.md:117 |
| sernau-spine | 35: `UpperTheory.One.vwin_of_row` (Weak) | place supported; which of the two not scored | results/sernau-spine.md:118 |
| sernau-spine | 36: `…automorphic_window_of_inputs` (Weak) | place supported; correspondence not scored | results/sernau-spine.md:119 |
| sernau-spine | 37: `…depth_zero_residual_bc_cm` (Weak) | place supported | results/sernau-spine.md:120 |
| sernau-spine | 38: `…v_window_of_literal_automorphy_n` (Weak) | place supported; correspondence not scored | results/sernau-spine.md:121 |
| sernau-spine | 39: `…v_window_of_automorphy_csd_ss_mono_odd` (Weak) | place supported | results/sernau-spine.md:122 |
| sernau-spine | 40: `galoisRepresentations_of_thetaLift` (Strong for topic) | place supported | results/sernau-spine.md:123 |
| sernau-spine | 41, 42, 45: `geoOne_holds`, `vwin_of_hypotheses_H_E_alt`, `steps_holds` (None) | not scored | results/sernau-spine.md:124 |
| sernau-spine | 43: `topCovolSlim2_use_alt_alt` (Weak) | places supported; the shared quantity not scored | results/sernau-spine.md:125 |
| sernau-spine | 44: `geometric_realization_of_weight_one` (Weak) | place supported; weight one not scored | results/sernau-spine.md:126 |
| sernau-spine | 26: delta's other children (None) | not scored | results/sernau-spine.md:127 |
| sernau-spine | 51: Theorems A and B (None for separate entrances) | not scored | results/sernau-spine.md:128 |
| sernau-spine | 52: Theorem C (Weak) | place as in row 43; the common quantity not scored | results/sernau-spine.md:129 |
| sernau-spine | 53: `star_inequality` (None) | not scored | results/sernau-spine.md:130 |
| sernau-spine | 54 to 56: theta derivatives; seesaw and grid turns; Selmer and crystalline clauses (None) | not scored | results/sernau-spine.md:131 |

### Additional findings with their original measures

| Run | Finding | Recorded value or verdict | Evidence |
|---|---|---|---|
| stage4-real | preflight | **MATCH** | results/stage4-real.md:16 |
| stage4-real | build | **MATCH** | results/stage4-real.md:17 |
| stage4-real | verify | **MATCH** | results/stage4-real.md:18 |
| stage4-real | counts | **MATCH** | results/stage4-real.md:19 |
| stage4-real | fixed file sizes | **MATCH** | results/stage4-real.md:20 |
| stage4-real | other file sizes | **INFO** | results/stage4-real.md:21 |
| stage4-real | exception lines | **MATCH** | results/stage4-real.md:22 |
| stage4-real | rebuilt export | **MATCH** | results/stage4-real.md:23 |
| stage4-real | survey from the index | **MATCH** | results/stage4-real.md:24 |
| stage4-real | 32 stage-3 field answers from the index | **MATCH** | results/stage4-real.md:25 |
| stage4-compiled-real | preflight | **MATCH** | results/stage4-compiled-real.md:15 |
| stage4-compiled-real | build | **MATCH** | results/stage4-compiled-real.md:16 |
| stage4-compiled-real | verify | **MATCH** | results/stage4-compiled-real.md:17 |
| stage4-compiled-real | fingerprint | **MATCH** | results/stage4-compiled-real.md:18 |
| stage4-compiled-real | counts and source | **INFO** | results/stage4-compiled-real.md:19 |
| stage3b-order | lines defining an id = all lines - 1 meta line - declarations | ok | results/stage3b-order.md:28 |
| stage3b-order | ie: dense, so last = first + count - 1 | ok | results/stage3b-order.md:29 |
| stage3b-order | il: dense, so last = first + count - 1 | ok | results/stage3b-order.md:30 |
| stage3b-order | in: dense, so last = first + count - 1 | ok | results/stage3b-order.md:31 |
| stage4-reductor-first | (a) Reachable declaration lines, not counting the top | **1,468,389** of 1,468,418 (1,468,390 with the top) | results/stage4-reductor-first.md:12 |
| stage4-reductor-first | (b) Distinct expressions used | **1,065,212,063** of 1,065,214,335 (2,272 not used) | results/stage4-reductor-first.md:13 |
| stage4-reductor-first | (c) Axioms reached | `Classical.choice`, `Quot.sound`, `propext` | results/stage4-reductor-first.md:14 |
| stage4-reductor-first | By kind | axiom 3, def 214,231, inductive 7,969, opaque 91, quot 4, thm 1,246,091 | results/stage4-reductor-first.md:15 |
| stage4-reductor-first | Longest shortest route to the top | 52 hops | results/stage4-reductor-first.md:16 |
| stage4-reductor-first | Names used but not defined in the export | 0 | results/stage4-reductor-first.md:17 |
| stage4-five-roots | (A) everything reached, the five theorems included | **1,484,729** | results/stage4-five-roots.md:12 |
| stage4-five-roots | (B) (A) minus the five theorems | **1,484,724** | results/stage4-five-roots.md:13 |
| stage4-five-roots | (C) (A) minus any theorem no other of the five reaches | **1,484,724** | results/stage4-five-roots.md:14 |
| stage4-five-roots | all constants in the export | 1,484,733 | results/stage4-five-roots.md:15 |
| footprint-rh | `riemannHypothesis` rests on exactly `propext`, `Classical.choice`, `Quot.sound` | **HELD** · those three (not blind: measured before by another walk) | results/footprint-rh.md:11 |
| footprint-rh | `forward_references` is 0 and `passes` is 1 | **HELD** · 0 and 1 | results/footprint-rh.md:12 |
| spine-rh-record | The regions of the top's children do not overlap | **HELD** · they are separate subtrees of one tree, by construction; brute force did not test this for the small ones | results/spine-rh-record.md:14 |
| spine-rh-record | Their sizes add up to exactly 1,468,389 | **HELD** · 30,348 children, summing to 1,468,389, the number of declarations reached | results/spine-rh-record.md:15 |
| spine-rh-record | Every brute-force check matches (the three largest regions) | **HELD** · all three | results/spine-rh-record.md:16 |
| module-split-ladder | Every constant of every declaration in the index is listed exactly once | PASS (59,490 constants, 58,031 declaration lines) | results/module-split-ladder.md:19 |
| module-split-ladder | No declaration line has constants from two modules | PASS | results/module-split-ladder.md:20 |
| module-split-ladder | Every name beginning `Ladder.` maps to module `Ladder` | PASS (57) | results/module-split-ladder.md:21 |
| module-split-ladder | Nothing else maps to `Ladder` | PASS | results/module-split-ladder.md:22 |
| rh-inner-cut | Each cut keeps well under half of the export | **HELD** | results/rh-inner-cut.md:11 |
| rh-inner-cut | Its axioms are a subset of `propext`, `Classical.choice`, `Quot.sound` | **HELD** | results/rh-inner-cut.md:12 |
| rh-inner-cut | nanoda accepts it | **HELD** | results/rh-inner-cut.md:13 |
| ladder-cut | Each cut keeps well under half of the export | **HELD** | results/ladder-cut.md:11 |
| ladder-cut | Its axioms are a subset of `propext`, `Classical.choice`, `Quot.sound` | **HELD** | results/ladder-cut.md:12 |
| ladder-cut | nanoda accepts it | **HELD** | results/ladder-cut.md:13 |
| sernau-spine | Declarations reached, not counting the top | 216,558 | results/sernau-spine.md:11 |
| sernau-spine | Children of the top in the spine | 28,777 | results/sernau-spine.md:12 |
| sernau-spine | Depth of the spine | 36 | results/sernau-spine.md:13 |
| sernau-spine | Names used but not defined in the export | none | results/sernau-spine.md:14 |
| weil-neighbourhood | Declarations looked up | 255 | results/weil-neighbourhood.md:17 |
| weil-neighbourhood | Reached | **154** | results/weil-neighbourhood.md:18 |
| weil-neighbourhood | In the export but not reached | 0 | results/weil-neighbourhood.md:19 |
| weil-neighbourhood | Not found in the export under either spelling | **101** | results/weil-neighbourhood.md:20 |
| weil-neighbourhood | Of the reached: found under the private spelling | 3 | results/weil-neighbourhood.md:21 |
| weil-neighbourhood | Found under both spellings | 0 | results/weil-neighbourhood.md:22 |
| weil-neighbourhood | Hops of the reached | 9 to 36, median 25 | results/weil-neighbourhood.md:23 |
| stage4-cut-export | meta · lines or bytes dropped | 0 | results/stage4-cut-export.md:21 |
| stage4-cut-export | names · lines or bytes dropped | 96 | results/stage4-cut-export.md:22 |
| stage4-cut-export | levels · lines or bytes dropped | 0 | results/stage4-cut-export.md:23 |
| stage4-cut-export | expressions · lines or bytes dropped | 2,272 | results/stage4-cut-export.md:24 |
| stage4-cut-export | declarations · lines or bytes dropped | 28 | results/stage4-cut-export.md:25 |
| stage4-cut-export | **all** · lines or bytes dropped | **2,396** | results/stage4-cut-export.md:26 |
| stage4-cut-export | bytes · lines or bytes dropped | 145,324 | results/stage4-cut-export.md:27 |
| fact-audit | `Fact` constants in the export | 672 | results/fact-audit.md:225 |
| fact-audit | Not in the name list | 640 (now a lower bound) | results/fact-audit.md:226 |
| fact-audit | Excluded because the spelling is listed | 32, **unresolved**: the count is between 640 and 672 | results/fact-audit.md:227 |
| fact-audit | No leading binders, not in the list | 30 (with up to 10 more among the unresolved: 30 to 40) | results/fact-audit.md:228 |
| fact-audit | Reached by `riemannHypothesis` (of those not in the list) | 640, no region unresolved | results/fact-audit.md:229 |
| field-count | caraianiLocalGlobalDual · all declarations, no accessor added | 2 | results/field-count.md:25 |
| field-count | localLanglandsExists · all declarations, no accessor added | 1 | results/field-count.md:26 |
| field-count | galoisRepOfPolarizedPairLit · all declarations, no accessor added | 1 | results/field-count.md:27 |
| field-count | eliminator · all declarations, no accessor added | 0 | results/field-count.md:35 |
| field-count | `.recOn` users (listed, not added) · all declarations, no accessor added | 0 | results/field-count.md:36 |
| fingerprint-binder-blind | a binder's name · binder-blind hash | same | results/fingerprint-binder-blind.md:31 |
| fingerprint-binder-blind | a binder's kind · binder-blind hash | same | results/fingerprint-binder-blind.md:32 |
| fingerprint-binder-blind | a `let`'s name · binder-blind hash | same | results/fingerprint-binder-blind.md:33 |
| fingerprint-binder-blind | a binder's type · binder-blind hash | differs | results/fingerprint-binder-blind.md:34 |
| fingerprint-binder-blind | ordinary (run again for comparison) · differing | 1,861 | results/fingerprint-binder-blind.md:44 |
| fingerprint-binder-blind | binder-blind · differing | **0** | results/fingerprint-binder-blind.md:45 |

Rubinstein’s 1,484,729 is a published comparator value. His counting method is unspecified in this record (`results/stage4-five-roots.md:43–49`). Adriazola’s 54 source instances and Epstein’s 195/4 figures are attributed claims in `results/fact-audit-prereg.md:3–11` and `results/literature-bundles-prereg.md:3–12`. A prior paper is not a second AI lane. Claude in chat and Claude Code share Anthropic as model maker. Where controls were proposed but only a patched real-data rerun is documented here (e.g. `results/field-count-2.md:65–76` and `results/askianakis-crosswalk-2.md:226–231`), the reported real-data result stands on its own. No extra stone was inferred for a hypothetical failure on the original code.

## Public-facing claims and catalogue entries

Each row maps a public statement to the credited run or to its administrative status. Institutional roles, invitations and counts of commitments are not checks. Contributor handles on catalogue items are preserved. They do not establish that a second person ran something.

| File and line | Public claim or item | Maker, checker and method | Class / ledger record |
| --- | --- | --- | --- |
| README.md:77 | The index | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · stage4-compiled-real |
| README.md:78 | First measurement | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · stage4-reductor-first |
| README.md:79 | Five-theorem count | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · stage4-five-roots |
| README.md:80 | Path finder | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · pathfinder-ladder |
| README.md:81 | Readable routes | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · readable-routes-examples |
| README.md:82 | Reading list | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · reading-list-rh |
| README.md:83 | Statement check | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · challenge-statement-check |
| README.md:84 | Arena rehearsal | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · arena-rehearsal |
| README.md:85 | Spine | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · spine-ladder |
| README.md:86 | RH spine | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · spine-rh-record |
| README.md:87 | Reading-list fingerprints | Shelf / Claude (Anthropic), under Timmy’s direction; Codex (OpenAI) (review only); kernel or script run | AI work, not a stone · reading-list-fingerprints / clause-watch-rehearsal / fingerprint-binder-blind |
| README.md:88 | Kernel-ready cuts, ladder | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · ladder-cut |
| README.md:89 | Kernel-ready cuts, inside RH | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · rh-inner-cut |
| README.md:90 | Lean's own kernel on the cuts | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · cuts-leanchecker |
| README.md:91 | Catalogue and cairns | Claude Code (Anthropic); none separately recorded; kernel or script run | AI work, not a stone · stage5-v0 |
| README.md:92 | A named theorem inside RH | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · corgk |
| README.md:93 | Proof Microscope | Codex (OpenAI) and Claude Code (Anthropic); none separately recorded; kernel or script run | AI work, not a stone · Proof Microscope acceptance |
| README.md:94 | Axiom footprint | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · footprint-rh |
| README.md:98 | 45 commitments awaiting an outsider. No blind answer or reveal is reported. | Shelf / Claude (Anthropic); none; none | AI work, not a stone · Blind commitments |
| README.md:124 | S2 canonical answers match across the recorded machines. The same operator made the runs. | Shelf / Claude (Anthropic), under Timmy’s direction; same Claude operator; kernel or script run | AI work, not a stone · cross-machine-s2 |
| README.md:131 | Machine `cloud-workspace`. 24 of 24 passed | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · mvp-results |
| README.md:132 | Machine `cloud-workspace`. 7 of 7 as pre-registered | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · stage2-results |
| README.md:133 | RH survey, duplicate-ID mismatch and field-opening receipts. The later order check addresses the mismatch. | timmy (recorded runner), Claude-assisted Shelf; none separately recorded; kernel or script run | AI work, not a stone · stage3-rh |
| README.md:134 | Order and defined-before-use census on the original export. No forward references. | timmy (recorded runner), Claude-assisted Shelf; none separately recorded; kernel or script run | AI work, not a stone · stage3b-order |
| README.md:135 | Compiled builder compared the real export’s index to the reference builder and checked files against its manifest. | Shelf / Claude (Anthropic), under Timmy’s direction; none separately recorded; kernel or script run | AI work, not a stone · stage4-compiled-real |
| CATALOG.md:15 | Kernel-ready cut: Ladder.odd_meets_gauss (derived from `4a673ad4225d`) · `1be496a5934e` · LEAN-CONFIRMED · checked by its maker | Wesleystone88 (recorded handle); Wesleystone88: kernel, nanoda 0.4.17, strict, 600 constants | AI work, not a stone |
| CATALOG.md:16 | Kernel-ready cut: List.length_append (derived from `4a673ad4225d`) · `b937f1e6c5fc` · LEAN-CONFIRMED · checked by its maker | Wesleystone88 (recorded handle); Wesleystone88: kernel, nanoda 0.4.17, strict, 587 constants | AI work, not a stone |
| CATALOG.md:17 | Kernel-ready cut: Nat.add_comm (derived from `4a673ad4225d`) · `69136986e041` · LEAN-CONFIRMED · checked by its maker | Wesleystone88 (recorded handle); Wesleystone88: kernel, nanoda 0.4.17, strict, 574 constants | AI work, not a stone |
| CATALOG.md:18 | The Odd Ladder export · `4a673ad4225d` · SINGLE-RUN · checked by its maker | Wesleystone88 (recorded handle); Wesleystone88: written test, its index rebuilds it byte for byte | AI work, not a stone |
| CATALOG.md:19 | pcs-index/1 of the Odd Ladder export · `ad5b05a059cb` · SINGLE-RUN · checked by its maker | Wesleystone88 (recorded handle); Wesleystone88: second tool, the C builder writes the same files | AI work, not a stone |
| CATALOG.md:29 | Stage 3 answers (one expectation failed) · `13a38b3d9f05` · SINGLE-RUN · checked by its maker | Wesleystone88 (recorded handle); Wesleystone88: second tool, the survey and all 32 field values, recomputed from the index | AI work, not a stone |
| CATALOG.md:30 | Stage 3b answers: id order, defined before use · `437304aac430` · SINGLE-RUN · checked by its maker | Wesleystone88 (recorded handle); Wesleystone88: second tool, awk gave byte-identical answers | AI work, not a stone |
| CATALOG.md:31 | Stage 4 first reductor measurement · `c7724eee0a86` · SINGLE-RUN · checked by its maker | Wesleystone88 (recorded handle); Wesleystone88: second tool, the set of reached declarations only; same index and rules, not independent | AI work, not a stone |
| CATALOG.md:32 | Stage 4 five-theorem count · `0e0120410e40` · SINGLE-RUN · waiting | Wesleystone88 (recorded handle); none yet | AI work, not a stone |
| CATALOG.md:33 | Kernel-ready cut: Complex.exp_pi_mul_I (derived from `5ea74b912147`) · `37efdbc8e61c` · LEAN-CONFIRMED · checked by its maker | Wesleystone88 (recorded handle); Wesleystone88: kernel, nanoda 0.4.17, strict, 16252 constants | AI work, not a stone |
| CATALOG.md:34 | Kernel-ready cut: Nat.exists_infinite_primes (derived from `5ea74b912147`) · `98f720624dd4` · LEAN-CONFIRMED · checked by its maker | Wesleystone88 (recorded handle); Wesleystone88: kernel, nanoda 0.4.17, strict, 3099 constants | AI work, not a stone |
| CATALOG.md:35 | Kernel-ready cut: irrational_sqrt_two (derived from `5ea74b912147`) · `8959b0046a6f` · LEAN-CONFIRMED · checked by its maker | Wesleystone88 (recorded handle); Wesleystone88: kernel, nanoda 0.4.17, strict, 11283 constants | AI work, not a stone |
| CATALOG.md:36 | Reachable cut for riemannHypothesis (no kernel has checked it) (derived from `5ea74b912147`) · `307a7d8f930f` · SINGLE-RUN · checked by its maker | Wesleystone88 (recorded handle); Wesleystone88: second tool, it is a prefix of the stored export, compared byte for byte | AI work, not a stone |
| CATALOG.md:37 | The RH export · `5ea74b912147` · SINGLE-RUN · brought in | Wesleystone88 (brought in) (recorded handle); published external export, with local digest and reconstruction checks | others' machine check (external provenance, E01); AI work, not a stone (local checks) |
| CATALOG.md:38 | pcs-index/1 of the RH export · `5a4ed377f562` · SINGLE-RUN · checked by its maker | Wesleystone88 (recorded handle); Wesleystone88: second tool, the C builder gives the same fingerprint (not a clean-room build) | AI work, not a stone |
| CATALOG.md:39 | Stage 4 run: the index built and verified · `d60da2b4b44d` · SINGLE-RUN · checked by its maker | Wesleystone88 (recorded handle); Wesleystone88: second tool, the index fingerprint | AI work, not a stone |
| STONES.md:17–24,55–57,76–81 | Human participation ladder, promised credit and RH module-list request. Only a Ladder baseline is present here. | Shelf, no outside checker credited; kernel or script run for the Ladder. | AI work, not a stone · Odd Ladder fingerprint / module-split-ladder |
| STONES.md:44–52 | Reference run with version, count and digest. | Shelf; none separately recorded; kernel and fingerprint script. | AI work, not a stone · Odd Ladder fingerprint |
| CONTRIBUTORS.md:5–8,16–21 | Current human roll is empty; Timmy is founder, decision maker and machine owner. | No second person entered on the roll; none. | human stone · zero records |
| CONTRIBUTORS.md:28–37 | Claude in chat plans; Claude Code builds and runs; Codex reviews; Dot reports public sources. | Anthropic / OpenAI credited separately. A review or merge decision alone establishes no cross-lane rerun. | AI work, not a stone · team attribution; actual reruns listed above |
| README.md:17–20,150–158; CONTRIBUTORS.md:39–43 | Project and toolchain credits, Ladder illustration and demo, outside proof authors and editions. | Timmy, Claude, GPT and external authors as individually credited. These are authorship and tooling statements. | No separate result; Ladder baseline above |
| cairns/Wesleystone88.md:3–11,28–34; an unpublished draft outside this repository | Generated human cairn has zero entries. The draft said “Every stage so far” in a Stones column; it was edited on 8 December 2026. | The source credits authorship, operation and AI assistance. No attested second-person agreement is listed. | human stone · zero records; published wording: [CONTRIBUTORS.md](https://github.com/Wesleystone88/Proof-Cairn-Shelf/blob/4872f184b4020349e1f205849f1d715dcf16d619/CONTRIBUTORS.md#L5-L9) and [STONES.md](https://github.com/Wesleystone88/Proof-Cairn-Shelf/blob/4872f184b4020349e1f205849f1d715dcf16d619/STONES.md#L78-L101) at the merge |

## Recorded revisions

The snapshot pin applies to every main-file reference in this ledger. Additional commit identifiers below are copied from the indicated source lines. A source-tree revision, a prior registration and a test commit identify different objects.

| Report | Revision(s) printed in the record | Source line |
|---|---|---|
| results/anygeometry-pin.md | `40e56bab026552e089d7afcfeff08d2defb9c005`, `e50d09817ad81469f737e8f637561e6ccf86c670` | 3 |
| results/anygeometry-pin.md | `40e56bab` | 7 |
| results/anygeometry-pin.md | `e50d0981` | 22 |
| results/askianakis-crosswalk-2.md | `40e56bab` | 17 |
| results/askianakis-crosswalk.md | `40e56bab` | 17 |
| results/clause-watch-rehearsal.md | `03436f9` | 4 |
| results/cuts-leanchecker.md | `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` | 3 |
| results/fact-audit.md | `4b977c6` | 3 |
| results/field-count.md | `40e56bab` | 99 |
| results/footprint-rh.md | `42c1136` | 5 |
| results/literature-bundles.md | `da68d46` | 3 |
| results/overnight-2026-11-29.md | `1a626b9` | 31 |
| results/overnight-2026-11-29.md | `7fae053` | 62 |
| results/overnight-2026-11-30.md | `7fd8962` | 35 |
| results/overnight-2026-11-30.md | `808f582` | 62 |
| results/rh-inner-cut.md | `bcb2cf0` | 3 |
| results/sernau-check.md | `72fead102f663d5c7a407964a13dc0cf9d977207`, `56a005855ea17e0b0958f73ec801ae140b0a1679` | 3 |
| results/sernau-check.md | `eb6cafb7` | 16 |
| results/sernau-replication-prereg.md | `72fead102f663d5c7a407964a13dc0cf9d977207`, `56a005855ea17e0b0958f73ec801ae140b0a1679` | 5 |
| results/source-check.md | `40e56bab` | 1 |
| results/source-check.md | `40e56bab026552e089d7afcfeff08d2defb9c005` | 28 |
| results/source-check.md | `9730b9a` | 43 |
| results/stage4-five-roots.md | `808f582` | 4 |
| results/stage5-v0.md | `e50d09817ad81469f737e8f637561e6ccf86c670` | 47 |
| results/stage5-v0.md | `17963c0` | 88 |
| results/logs/overnight-log.md | `1a626b9` | 30 |
| results/logs/overnight-log.md | `7fae053` | 61 |
| results/logs/overnight2-log.md | `7fd8962` | 34 |
| results/logs/overnight2-log.md | `808f582` | 61 |
| results/stage5-v0.md | `97bd02b` | 3–4 |
| results/askianakis-crosswalk.md | `5368c189c53ad0b3e8dde49133a58ae754a31fa1` | 13–15 |
| results/field-count.md | `72fead102f663d5c7a407964a13dc0cf9d977207` | 84–85 |

## Other files under results/

One row per accompanying file. The “record” column identifies the claim above to which the file belongs. For raw rows, manifests, logs and timing receipts this is supporting evidence for the indicated check. Pre-registrations and blind commitments report no new finding. No sealed answer or salt was consulted.

| File | Role and associated finding | Evidence locator |
| --- | --- | --- |
| results/anygeometry-pin-2.receipt.json | Execution receipt · anygeometry-pin | results/anygeometry-pin-2.receipt.json:1 |
| results/anygeometry-pin-archive.receipt.json | Execution receipt · anygeometry-pin | results/anygeometry-pin-archive.receipt.json:1 |
| results/anygeometry-pin.receipt.json | Execution receipt · anygeometry-pin | results/anygeometry-pin.receipt.json:1 |
| results/arena-rehearsal.json | Structured record · arena-rehearsal | results/arena-rehearsal.json:1 |
| results/askianakis-crosswalk-2.json | Structured record · askianakis-crosswalk-2 | results/askianakis-crosswalk-2.json:1 |
| results/askianakis-crosswalk-2.receipt.json | Execution receipt · askianakis-crosswalk-2 | results/askianakis-crosswalk-2.receipt.json:1 |
| results/askianakis-crosswalk.json | Structured record · askianakis-crosswalk | results/askianakis-crosswalk.json:1 |
| results/askianakis-crosswalk.receipt.json | Execution receipt · askianakis-crosswalk | results/askianakis-crosswalk.receipt.json:1 |
| results/background-load-batch7.receipt.json | Execution receipt · background-load | results/background-load-batch7.receipt.json:1 |
| results/blind-round-1.json | Unrevealed public commitment list · Blind commitments | README.md:98–99; OUTSIDER.md:24–32 |
| results/challenge-statement-check-prereg.md | Pre-run specification · challenge-statement-check | results/challenge-statement-check-prereg.md:1–3 |
| results/clause-watch-rehearsal-changed.tsv | Tabular output · clause-watch-rehearsal | results/clause-watch-rehearsal-changed.tsv:1 |
| results/clause-watch-rehearsal-prereg.md | Pre-run specification · clause-watch-rehearsal | results/clause-watch-rehearsal-prereg.md:1–3 |
| results/fact-audit-batch7.receipt.json | Execution receipt · fact-audit | results/fact-audit-batch7.receipt.json:1 |
| results/fact-audit-prereg.md | Pre-run specification · fact-audit | results/fact-audit-prereg.md:1–3 |
| results/field-count-2.json | Structured record · field-count-2 | results/field-count-2.json:1 |
| results/field-count-2.receipt.json | Execution receipt · field-count-2 | results/field-count-2.receipt.json:1 |
| results/field-count-close.receipt.json | Execution receipt · P03 / outside field-count comparison | results/field-count-close.receipt.json:1 |
| results/field-count-prereg.md | Pre-run specification · field-count | results/field-count-prereg.md:1–3 |
| results/field-count-provenance-rh.json | Structured record · field-count-2 (input provenance) | results/field-count-provenance-rh.json:1 |
| results/field-count.json | Structured record · field-count | results/field-count.json:1 |
| results/field-count.receipt.json | Execution receipt · field-count | results/field-count.receipt.json:1 |
| results/footprint-rh-prereg.md | Pre-run specification · footprint-rh | results/footprint-rh-prereg.md:1–3 |
| results/footprint-rh.json | Structured record · footprint-rh | results/footprint-rh.json:1 |
| results/heavy-branch-labels.json | Structured record · heavy-branch-labels / A01 | results/heavy-branch-labels.json:1 |
| results/heavy-branch-labels.receipt.json | Execution receipt · heavy-branch-labels / A01 | results/heavy-branch-labels.receipt.json:1 |
| results/heavy-branch-pins.json | Structured record · A01 | results/heavy-branch-pins.json:1 |
| results/heavy-branch-pins.receipt.json | Execution receipt · A01 | results/heavy-branch-pins.receipt.json:1 |
| results/heavy-branch-sources.json | Structured record · A01 (source configuration) | results/heavy-branch-sources.json:1 |
| results/heavy-branch-statements.receipt.json | Execution receipt · heavy-branch-statements / A03 | results/heavy-branch-statements.receipt.json:1 |
| results/ladder-cut-prereg.md | Pre-run specification · ladder-cut | results/ladder-cut-prereg.md:1–3 |
| results/ladder-cut.json | Structured record · ladder-cut | results/ladder-cut.json:1 |
| results/literature-bundles-batch7-anyname.receipt.json | Execution receipt · literature-bundles | results/literature-bundles-batch7-anyname.receipt.json:1 |
| results/literature-bundles-batch7.receipt.json | Execution receipt · literature-bundles | results/literature-bundles-batch7.receipt.json:1 |
| results/literature-bundles-direct-batch8.receipt.json | Execution receipt · literature-bundles | results/literature-bundles-direct-batch8.receipt.json:1 |
| results/literature-bundles-direct.receipt.json | Execution receipt · literature-bundles | results/literature-bundles-direct.receipt.json:1 |
| results/literature-bundles-prereg.md | Pre-run specification · literature-bundles | results/literature-bundles-prereg.md:1–3 |
| results/open-steps.json | Structured record · open-steps / A02 | results/open-steps.json:1 |
| results/open-steps.receipt.json | Execution receipt · open-steps / A02 | results/open-steps.receipt.json:1 |
| results/rh-inner-cut-prereg.md | Pre-run specification · rh-inner-cut | results/rh-inner-cut-prereg.md:1–3 |
| results/rh-inner-cut.json | Structured record · rh-inner-cut | results/rh-inner-cut.json:1 |
| results/sernau-replication-prereg.md | Pre-run specification · sernau-check | results/sernau-replication-prereg.md:1–3 |
| results/source-check-fetch.receipt.json | Execution receipt · P01 (fetch) | results/source-check-fetch.receipt.json:1 |
| results/source-check.json | Structured record · P01 | results/source-check.json:1 |
| results/source-check.receipt.json | Execution receipt · P01 | results/source-check.receipt.json:1 |
| results/spine-rh-below-children.tsv | Tabular output · spine-rh-below | results/spine-rh-below-children.tsv:1 |
| results/spine-rh.json | Structured record · spine-rh | results/spine-rh.json:1 |
| results/stage3-rh-blind-round.json | Unrevealed public commitment list · Blind commitments | README.md:98–99; OUTSIDER.md:24–32 |
| results/stage3-rh.json | Structured record · stage3-rh | results/stage3-rh.json:1 |
| results/stage3b-order.json | Structured record · stage3b-order | results/stage3b-order.json:1 |
| results/stage4-compiled-real.json | Structured record · stage4-compiled-real | results/stage4-compiled-real.json:1 |
| results/stage4-costmap.json | Structured record · stage4-costmap | results/stage4-costmap.json:1 |
| results/stage4-five-roots-prereg.md | Pre-run specification · stage4-five-roots | results/stage4-five-roots-prereg.md:1–3 |
| results/stage4-five-roots.json | Structured record · stage4-five-roots | results/stage4-five-roots.json:1 |
| results/stage4-real.json | Structured record · stage4-real | results/stage4-real.json:1 |
| results/stage4-reductor-first.json.gz | Compressed result · stage4-reductor-first | results/stage4-reductor-first.md:3–22; CATALOG.md:31 |
| results/stage4-reductor-prereg.md | Pre-run specification · stage4-reductor-first | results/stage4-reductor-prereg.md:1–3 |
| results/stage4-reductor-sweep.json | Structured record · stage4-reductor-first (extra sweep) | results/stage4-reductor-sweep.json:1 |
| results/windows-demo-s2.json | Structured record · cross-machine-s2 | results/windows-demo-s2.json:1 |
| results/sernau-build/build-attempt1.log | Build or process record · sernau-check | results/sernau-build/MANIFEST.md:22 |
| results/sernau-build/build-attempt2.log | Build or process record · sernau-check | results/sernau-build/MANIFEST.md:23 |
| results/sernau-build/build-times.log | Build or process record · sernau-check | results/sernau-build/MANIFEST.md:24 |
| results/sernau-build/build.log | Build or process record · sernau-check | results/sernau-build/MANIFEST.md:25 |
| results/sernau-build/cache-get.log | Build or process record · sernau-check | results/sernau-build/MANIFEST.md:26 |
| results/sernau-build/challenge-build.log | Build or process record · sernau-check | results/sernau-build/MANIFEST.md:27 |
| results/sernau-build/elan-install.log | Build or process record · sernau-check | results/sernau-build/MANIFEST.md:28 |
| results/sernau-build/gate.log | Build or process record · sernau-check | results/sernau-build/MANIFEST.md:16 |
| results/sernau-build/ix.err | Empty error stream · sernau-check | results/sernau-build/MANIFEST.md:30 |
| results/sernau-build/ix.out | Build or process record · sernau-check | results/sernau-build/MANIFEST.md:31 |
| results/sernau-build/ix.res.json | Build or process record · sernau-check | results/sernau-build/MANIFEST.md:32 |
| results/sernau-build/lc.err | Empty error stream · sernau-check | results/sernau-build/MANIFEST.md:33 |
| results/sernau-build/lc.out | Build or process record · sernau-check | results/sernau-build/MANIFEST.md:34 |
| results/sernau-build/lc.res.json | Build or process record · sernau-check | results/sernau-build/MANIFEST.md:35 |
| results/sernau-build/memwatch.log | Build or process record · sernau-check | results/sernau-build/MANIFEST.md:16 |
| results/sernau-build/printaxioms.out | Build or process record · sernau-check | results/sernau-build/MANIFEST.md:37 |
| results/sernau-build/progress.py | Build helper · sernau-check | results/sernau-build/MANIFEST.md:38 |
| results/sernau-build/runcheck.ps1 | Build helper · sernau-check | results/sernau-build/MANIFEST.md:39 |
| results/sernau-build/runcheck.py | Build helper · sernau-check | results/sernau-build/MANIFEST.md:40 |
| results/sernau-build/STOP_GATE | Empty stop marker · sernau-check | results/sernau-build/MANIFEST.md:20 |
| results/sernau-build/STOP_WATCH | Empty stop marker · sernau-check | results/sernau-build/MANIFEST.md:21 |

The archive match is indexed as P01 at `results/source-check.md:3–47`. The dated public human-credit count is at `CONTRIBUTORS.md:5–8`. The [AI cairn](../AI-CAIRN.md) records the 11 AI stones, three candidates and unsettled comparisons. The human roll has zero stones.
