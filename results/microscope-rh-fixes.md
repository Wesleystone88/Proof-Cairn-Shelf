# Results: two fixes to the Microscope's RH page

9 December 2026, Claude Code, for hub memo 20261208-010. Against `results/microscope-rh-fixes-prereg.md`, committed
and pushed first (`c42cfa6`). Not published, not merged.

## What was done

- `.github/ISSUE_TEMPLATE/step-check.md` is new; `stone-1.md` is untouched. "Check this step" opens it. It asks what
  the step states, whether it follows from the declarations it uses, and what the visitor opened or ran.
- Each of the 29 restatements shows one sentence of Codex's own text and a link to the review at its row. The two
  reviews are kept unchanged in `results/codex-reviews/`; their sha256 are the ones pinned on 8 December. The page
  opens `exists_galRep_charpoly_eq_of_forall_embedding` with: "Missing from the input are the eventual clause
  `↑ℓ ∉ y.place.asIdeal`, the restriction `pure (placeOfEmb …) ≤ F`, and the joined filter for each per-embedding
  local condition."
- The sentence is picked by one rule (`codex_verdicts.py`): the first sentence that says what the statement leaves out
  or changes, or for "matches" what the header states. The words are Codex's; the choice of sentence is ours.

## Against the pre-registration

| | Result |
|---|---|
| F1 | **HELD.** 47 links, all on `github.com/Wesleystone88/Proof-Cairn-Shelf/issues/new`, `template=step-check.md`, keys template, title, body only. Longest 4,719 characters; 46 carry the statement, 1 does not (`New.Selmer.oddClassBound._proof_3`, as before) |
| F2 | **HELD.** No label, restatement, Codex verdict or Codex reason in any link body (the label test ignores the declaration's own name, source link and statement, where a word such as "Denominators" is part of the Lean text) |
| F3 | **HELD.** 29 of 29 reasons are sentences of their review, each found at the row its link names; the copies have the pinned sha256 |
| F4 | **HELD.** Against `64bb09a`: 47 `check_url`, 29 new `codex_reason`, 29 new `codex_url`, the verdicts file's hash and the tool fingerprint differ; nothing else in the data does |
| F5 | **HELD.** A second build into another folder is byte-identical (json and js) |
| F6 | **NOT HELD on the first run, then passes.** The first chain-test run did not start: a line in my new test was broken by the shell (a newline escape halved). Fixed. The next run failed two of my new checks, both mistakes in the tests, not in the data: the answer-blind test took "Denominators" in a declaration's own name as a label, and the row check looked for a short name where the review prints the full one; a third run failed on the template's own text ("verdict" in its description line), which I reworded. After that: chain tests 13/13 (browser included, none skipped), ladder tests 15/15, quick checks 30/30. The full suite was not run |

## Not done, not known

- The issue link has still not been tried on GitHub. GitHub may fill the form from the link's body and ignore the
  template's text; either way the link carries the same headings. Timmy will try one by hand.
- The review links point to `blob/main`, so they open only once this branch is merged.
- Codex's review (BATCH-20) read the 8 December snapshot, which has neither fix.
