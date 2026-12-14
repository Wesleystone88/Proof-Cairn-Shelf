Drafted by Codex (OpenAI), applied by Claude Code (Anthropic), 7 December 2026. A12 to A14 moved up by Claude Code, 14 December 2026.

# AI cairn · 7 December 2026, updated 14 December

**Human stones: 0 · AI stones: 14**

A stone here covers the specific comparison on its receipt. An observed discrepancy on fixed inputs can qualify. Fourteen named comparisons qualify under the adopted rule. A12 to A14 were candidates until 14 December, when writing from before each run was located. It is in job files kept outside this repository, so their dates cannot be checked from the repository alone; see [the dated record](results/p01-03-evidence.md). See the [approved rule](STONES.md#ai-stones-a-separate-cairn). Team and model makers: `CONTRIBUTORS.md:23–37`.

Ordinary citations use [the reviewed main revision](https://github.com/Wesleystone88/Proof-Cairn-Shelf/tree/4732b84da04d8112e24df5063ec42bc232cd6eed). In the replay records, `snapshot-dec11/dot-replays/` denotes the root of [the separately pinned replay revision](https://github.com/Wesleystone88/Proof-Cairn-Shelf/tree/efe467dcb675989609ec1a371746c4df43706377). A dated report that records an actual control run is identified as a narrative receipt when it has no separate process receipt. A prescribed test or a read-only approval alone is insufficient. Named control series are counted once, regardless of the number of observations in their tables.

## AI stones

### A01 · Heavy-branch quotation and location checks

- **What was checked.** Heavy-branch quotation and location checks. 154 of 155 exact pins agreed. Report line 168 gave a written range starting too late. The linked range and second PDF pin still held.
- **Made by.** Dot (GPT, OpenAI).
- **Checked by.** Claude Code (Anthropic).
- **Method and expectation.** Dot’s hashed report supplied the quotations and locators as input. The disagreement is a location in the same source. Offshoot selection, unfetched files and mathematical labels are outside the comparison.
- **Path.** results/heavy-branch-labels.md:5–12,466–485; tools/pin_check.py:265–274.
- **Date.** 5 Dec 2026.
- **Receipt.** results/heavy-branch-pins.json; results/heavy-branch-pins.receipt.json; results/heavy-branch-labels.receipt.json.

### A02 · Open-step locator check

- **What was checked.** Open-step locator check. Eight Askianakis IDs and their reported statuses, three sampled JustRH markers, two Holtz page labels and the listed digests of files actually read.
- **Made by.** Dot (GPT, OpenAI).
- **Checked by.** Claude Code (Anthropic).
- **Method and expectation.** Dot’s earlier report and its table are named inputs. The checker filtered the ledger and looked at the selected source locations. The 21-entry JustRH total and two Lean placeholders were carried over only.
- **Path.** results/open-steps.md:5–17,33–36,62–89; tools/open_steps.py:88–103.
- **Date.** 5 Dec 2026.
- **Receipt.** results/open-steps.receipt.json:9,29,62; results/open-steps.json.

### A03 · All 17 listed hashes for the statement sheet equal the files read

- **What was checked.** All 17 listed hashes for the statement sheet equal the files read.
- **Made by.** Dot (GPT, OpenAI).
- **Checked by.** Claude Code (Anthropic).
- **Method and expectation.** Dot’s earlier hashed report contains the expected digest list. Scope ends at file identity. Eleven restatements and three handoffs were presented for reading.
- **Path.** results/heavy-branch-statements.md:5–18,20–36; tools/statement_sheet.py:83–90.
- **Date.** 5 Dec 2026.
- **Receipt.** results/heavy-branch-statements.receipt.json:9,21,54. The digest on line 55 is for [the generated sheet at dbe7aec](https://github.com/Wesleystone88/Proof-Cairn-Shelf/blob/dbe7aec/results/heavy-branch-statements.md). The current sheet carries revised attribution.

### A04 · A01, A19 and G23 sample records

- **What was checked.** A01, A19 and G23 sample records. GitHub sample rows agree with the ledger. The arXiv samples agree on shared columns.
- **Made by.** Dot (GPT, OpenAI).
- **Checked by.** Claude Code (Anthropic).
- **Method and expectation.** The two named CSVs were supplied to the checker as fixed inputs. The arXiv-only columns are reproduced as given. No full arXiv ancillary CSV was available.
- **Path.** results/askianakis-crosswalk.md:211–220; results/askianakis-crosswalk-2.md:226–231.
- **Date.** 4 Dec 2026.
- **Receipt.** results/askianakis-crosswalk.receipt.json:29–36,69; results/askianakis-crosswalk.json.

### A05 · The scored locations on the readable Sernau spine, including the exact file for New.grh

- **What was checked.** The scored locations on the readable Sernau spine, including the exact file for New.grh. Unscored roles, region sizes and mathematical equivalences are excluded.
- **Made by.** Codex (OpenAI).
- **Checked by.** Claude Code (Anthropic).
- **Method and expectation.** The unchanged prospective map preceded the run. Claude Code reports querying the actual index, including direct uses, and correcting its later interpretation after C18. The C18 reading earns no separate credit.
- **Path.** results/sernau-spine.md:3–5,101–133.
- **Date.** 2 Dec 2026.
- **Receipt.** results/sernau-spine.md:5,107–133 (dated run and row-level observations).

### A06 · Catalogue draft controls

- **What was checked.** Catalogue draft controls. Eight of ten new checks failed on the original draft. The report lists the issues and fixes individually.
- **Made by.** Codex (OpenAI).
- **Checked by.** Claude Code (Anthropic).
- **Method and expectation.** The run cites Codex’s review and says the new cases were tried against the draft first. Credit covers the observed draft behavior as a group. It does not attach the eight failures to eight inferred cases.
- **Path.** results/stage5-v0.md:3,60–73; tests/check_catalog.py:30.
- **Date.** 30 Nov 2026.
- **Receipt.** results/stage5-v0.md:62–73 (run record).

### A07 · Second review

- **What was checked.** Second review. Six MUST findings on catalogue, statement coverage and spine output reproduced within the limits of the controls.
- **Made by.** Codex (OpenAI).
- **Checked by.** Claude Code (Anthropic).
- **Method and expectation.** Claude Code copied each review’s control and ran it on unchanged code before the fix. The cases that already succeeded, unperformed binder rewrite and later suite failure remain separately documented.
- **Path.** results/review2-fixes.md:3–24,26–39.
- **Date.** 1 Dec 2026.
- **Receipt.** results/review2-fixes.md:9–16 (per-control receipt).

### A08 · Third review

- **What was checked.** Third review. Six MUST findings reproduced on intake, module lookup, clause watch and axiom footprint.
- **Made by.** Codex (OpenAI).
- **Checked by.** Claude Code (Anthropic).
- **Method and expectation.** Claude Code wrote the controls from the written review, ran them on unchanged code, then fixed them. The separate document edits, the unrun causal question and full RH footprint are outside this receipt.
- **Path.** results/review3-fixes.md:3–18,20–41.
- **Date.** 1 Dec 2026.
- **Receipt.** results/review3-fixes.md:11–18 (branch and test per finding).

### A09 · Fact-audit spelling collision

- **What was checked.** Fact-audit spelling collision. A synthetic export reproduced Codex’s predicted join error.
- **Made by.** Codex (OpenAI).
- **Checked by.** Claude Code (Anthropic).
- **Method and expectation.** Review C15 supplied the same-printing names. The rerun placed uncertain exclusions in an unresolved group. This credit concerns the defect, not the estimate of 54 or the entire real-data count.
- **Path.** results/fact-audit.md:219–231; tests/check_fact_audit.py:2–10.
- **Date.** 2 Dec 2026.
- **Receipt.** results/fact-audit.md:221–231 (control and rerun); results/fact-audit-batch7.receipt.json (real-data follow-up).

### A10 · Bundle walker dropped leading-lambda domains and called unresolved flow an unused field

- **What was checked.** Bundle walker dropped leading-lambda domains and called unresolved flow an unused field. The synthetic control showed both defects.
- **Made by.** Codex (OpenAI).
- **Checked by.** Claude Code (Anthropic).
- **Method and expectation.** C15 specified the cases before Claude Code’s run of the old implementation. Four of seven checks failed before the fix. Real-input counts remained as recorded.
- **Path.** results/literature-bundles.md:118–124; tests/check_literature_bundles.py:2–14.
- **Date.** 2 Dec 2026.
- **Receipt.** results/literature-bundles.md:120 (control results); results/literature-bundles-batch7.receipt.json (real-data follow-up).

### A11 · Direct bundle walker

- **What was checked.** Direct bundle walker. The exclusion set, projection receiver slot and leading-lambda domains had the three defects named by C20.
- **Made by.** Codex (OpenAI).
- **Checked by.** Claude Code (Anthropic).
- **Method and expectation.** Claude Code tried all three on a synthetic export first. Ten checks failed before the fix. The post-hoc real-input 195/4 count retained its original status.
- **Path.** results/literature-bundles.md:99–105,116; tests/check_literature_direct.py:2–9.
- **Date.** 3 Dec 2026.
- **Receipt.** results/literature-bundles.md:103–105 (control results); results/literature-bundles-direct-batch8.receipt.json (follow-up).

### A12 · Archive versus mirror 40e56bab

- **What was checked.** Archive versus mirror 40e56bab. All 175,190 files matched by path, Git blob ID and executable bit. No executable files on either side. Listed as candidate P01 until 14 December.
- **Made by.** Dot (GPT, OpenAI).
- **Checked by.** Claude Code (Anthropic).
- **Method and expectation.** Distinct implementations and makers are documented. Before the run, a job file relaying Dot’s report recorded the exact all-files comparison expected ([the dated record](results/p01-03-evidence.md); found 14 December). That file is outside this repository. The run’s own report says descriptive and not pre-registered. The 3 December archive listing had already recorded 175,190 entries. Commit 9730b9a concerns a three-file control.
- **Path.** results/source-check.md:3–4,12–21,27–32,41–47; results/anygeometry-pin.md:11–13,24–30.
- **Date.** 4 Dec 2026.
- **Receipt.** results/source-check.receipt.json:15,48; results/source-check-fetch.receipt.json; results/source-check.json; results/p01-03-evidence.md.

### A13 · Askianakis A01 declaration and aggregate crosswalk

- **What was checked.** Askianakis A01 declaration and aggregate crosswalk. Claude Code reports 58/58 producer links and 56 distinct ordered pairs. Listed as candidate P02 until 14 December.
- **Made by.** Dot (GPT, OpenAI).
- **Checked by.** Claude Code (Anthropic).
- **Method and expectation.** Before the run, a job file relaying Dot’s report recorded the A01 declaration, 58 of 58 producer links and 56 distinct ordered pairs ([the dated record](results/p01-03-evidence.md); found 14 December). That file is outside this repository. The sample-row comparison is A04 and is not counted again here.
- **Path.** results/askianakis-crosswalk.md:5–8,20–24,211–230.
- **Date.** 4 Dec 2026.
- **Receipt.** results/askianakis-crosswalk.receipt.json:29–36,69; results/p01-03-evidence.md.

### A14 · Exact-name absence in both Sernau trees at 72fead10

- **What was checked.** Exact-name absence in both Sernau trees at 72fead10. The search recorded zero matching lines in each tree, with a positive control. Listed as candidate P03 until 14 December.
- **Made by.** Dot (GPT, OpenAI).
- **Checked by.** Claude Code (Anthropic).
- **Method and expectation.** Before the run, a job file relaying Dot’s report recorded no match in either edition, the pin 72fead102f663d5c7a407964a13dc0cf9d977207 and 818 and 807 tracked files ([the dated record](results/p01-03-evidence.md); found 14 December). That file is outside this repository. James’s earlier non-blind confirmation concerns the readable edition only.
- **Path.** results/field-count.md:79–96,144–146.
- **Date.** 5 Dec 2026.
- **Receipt.** results/field-count-close.receipt.json:12,45; results/field-count.md:84–96; results/p01-03-evidence.md.

## AI stone candidates

None on 14 December 2026. P01, P02 and P03 are now A12, A13 and A14.

## Unsettled replays

### U01 · Puzzle replay A

- **What was checked.** Puzzle replay A. NOT HELD. Two changed inputs, workbook.pdf and the Clay page, and one moved workbook anchor, Theorem 5.4.3 on page 44.
- **Made by.** Dot (GPT, OpenAI).
- **Checked by.** Claude Code (Anthropic).
- **Method and expectation.** Expectation committed first at 764cd37. Native run stopped at the workbook hash. The separate xpdf diagnosis found 53/55 expected digests and 67/68 anchors. No new bytes or pages were substituted.
- **Path.** snapshot-dec11/dot-replays/results/dot-replays-prereg.md:13–21; snapshot-dec11/dot-replays/results/dot-replays.md:9,14–34.
- **Date.** 7 Dec 2026.
- **Receipt.** snapshot-dec11/dot-replays/results/dot-replays-A.receipt.json:17–18.

### U02 · Atlas replay B

- **What was checked.** Atlas replay B. NOT HELD. The ordinary diff was nonempty. Claude Code reports that the sole difference was Windows CRLF.
- **Made by.** Dot (GPT, OpenAI).
- **Checked by.** Claude Code (Anthropic).
- **Method and expectation.** The prior rule required an empty ordinary diff and exit 0. Exit 1 is recorded. Stripping trailing CR gave an empty diagnostic diff.
- **Path.** snapshot-dec11/dot-replays/results/dot-replays-prereg.md:25–38; snapshot-dec11/dot-replays/results/dot-replays.md:36–47.
- **Date.** 7 Dec 2026.
- **Receipt.** snapshot-dec11/dot-replays/results/dot-replays-B.receipt.json:17–18,43–46.

The prior archive count at `results/anygeometry-pin.md:24–30` is dated 3 December. The subsequent source-check receipt starts at 11:09:03 EST on 4 December. The source-check report names both model makers’ lanes and the independent implementations. It does not identify a pre-run written expected all-files comparison. A job file written before the run does; it settled P01, now A12, on 14 December without a new run ([the dated record](results/p01-03-evidence.md)).

The two overnight replays remain **NOT HELD**. Changed source bytes affected replay A. Line endings account for replay B’s ordinary diff. Both are unsettled. See [the original rules](https://github.com/Wesleystone88/Proof-Cairn-Shelf/blob/efe467dcb675989609ec1a371746c4df43706377/results/dot-replays-prereg.md#L13-L43) and [the recorded outcomes](https://github.com/Wesleystone88/Proof-Cairn-Shelf/blob/efe467dcb675989609ec1a371746c4df43706377/results/dot-replays.md#L9-L44). The [ledger](results/stone-ledger.md) also lists a separate unsettled field-count comparison. Its counters used different trees and no numerical comparison was possible. All three contribute zero stones.

A human using the standard process can later add a linked human record. The original AI record remains in this cairn.
