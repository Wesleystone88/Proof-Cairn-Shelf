# Results: Codex's must items on the Microscope's RH page

9 December 2026, Claude Code, for hub memo 20261208-010. Against `results/microscope-rh-fixes2-prereg.md`, committed
and pushed first (`acbfe7b`). Not published, not merged. Codex's review is `results/codex-reviews/batch-20/`: it read
the 8 December snapshot (`64bb09a`), found three must items and said **fix first**. It did not see the first two
fixes (`results/microscope-rh-fixes.md`).

## What was done

- **M1.** Beside Dot's restatement of `exists_galRep_charpoly_eq_of_forall_embedding` the page now shows "A limit of
  this summary": Codex's own words, naming `hF`, with links to the Lean lines 324 to 328 and to the review. We read
  those lines in the pinned source: 324 is `hF : pure (placeOfEmb (ε.comp (algebraMap E Ω))) ≤ F`, 325 to 328 are
  `h_one` with the joined filter `… ⊔ F`. Dot's text is unchanged.
- **M2.** Each issue body names the repository and commit of its own statement. `enoughInjectives` now says
  `leanprover-community/mathlib4` at `56a00585…`, with the Sernau edition on its own line; Sernau's own
  declarations say "same".
- **M3.** `step-check.md` and the generated body are Codex's proposed text: "a report of a check, not an award of a
  stone", whether the visitor had seen a summary, label, verdict or reason, what was checked, what the statement
  says, whether it follows, the evidence, what was left unchecked, AI help, credit. `labels` is empty. The body also
  says the statement is a fragment. The file keeps the name `step-check.md` that memo 010 gave, not Codex's
  `check-proof-step.md`.

## Against the pre-registration

| | Result |
|---|---|
| G1 | **HELD.** 47 links, all with `template=step-check.md`, keys template, title and body only; every body holds the intro, every question and the commit; longest link 6,858 characters (limit 7,500); 46 still carry the statement, 1 does not (`oddClassBound._proof_3`, as before) |
| G2 | **HELD.** Each body's repository and commit are those of its own source link; `enoughInjectives` names Mathlib `56a00585…`; Sernau's nodes say "same" |
| G3 | **HELD.** No label, restatement, Codex verdict or Codex reason in any body. (The questions themselves use the words "summary, label, verdict or verdict reason", to ask what the visitor had seen) |
| G4 | **HELD.** The limit's text is exactly Codex's quotation at line 80 of its review; it is on that one restatement and no other; the browser check finds it with both links |
| G5 | **HELD.** Against the data of `7b7f244` only `check_url` (47), the one `limit`, the verdicts-file input and the tool fingerprint differ |
| G6 | **HELD.** A second build into another folder is byte-identical |
| G7 | **HELD.** Chain tests 14/14 (browser included, none skipped), ladder tests 15/15, quick checks 30/30, first run. The full suite was not run |

## What Codex asked for that is not done

These need Timmy's decision or are not text changes. Nothing here blocks the data; some matter before publishing.

- **A source-only entry.** Codex proposes a separate way in that shows no summary, label or verdict until the visitor
  has written their reading. The page shows everything at once today; the body now records what the visitor had seen,
  but does not prevent it.
- **Plain words on the page (Codex "should"):** say how the trunk was chosen and that side regions are shown only by
  their head; say what a stone is; label Dot's text "Quoted AI summary (technical; unverified)" and add a short
  orientation; rename "Expand direct dependencies".
- **Pins:** the restatement sheets link to `main`; the four Rubinstein outline PDFs have no recorded digest.
- **Links from the page** to its pre-registration and results.
- **The live check.** Codex asks for the link to be opened in a signed-in GitHub draft for `riemannHypothesis`,
  `enoughInjectives`, a long private statement and `oddClassBound._proof_3`, and closed without submitting. Not done
  here (it needs Timmy's session). Whether GitHub fills the form from the link and ignores the template's own text is
  not known.
- **Resource record (Codex "should"):** the build receipts of every build, and a note on how the 3 GB and 1 GB limits
  were watched. The builds of 9 December ran one after another, but no memory monitor or receipt wrapper was used on them, so there is no record that the limits held; the 8 December build peaked at 1.3 GB.
- The review links point to `blob/main`; they open only once this branch is merged.
