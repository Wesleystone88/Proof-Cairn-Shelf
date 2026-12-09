# Batch 20 C39 review handoff — untested

This is the revised BATCH-20 run requested for reviews-20. Source: snapshot-dec15 after/ at 64bb09a319650d943f5fe2b37bfc100caf850fd5, as recorded in READY.md. The task's announced parallel fixes are not in that candidate and are not assumed complete.

Made: [standing and invitation review](standing_invitation.md), [statement comparisons](fidelity.md), [pre-registration and the three main confusing spots](prereg_plain_words.md), and [exact issue-template text plus reason priorities](template_and_reasons.md). Reread every trunk statement and the two side headers in the comparison table. The template proposal is review text only; no project file was changed.

## MUST items

- M1: Show the specific omitted hF hypothesis and scoped premise beside exists_galRep_charpoly_eq_of_forall_embedding's quoted summary, with attributed reason evidence, rather than only “matches with a difference.”
- M2: Give enoughInjectives its actual Mathlib source pin in the issue body; identify the Sernau edition pin separately.
- M3: Replace the ladder-specific template and generated body together; ask whether the step follows and for evidence, omit our answer, and record prior exposure rather than asserting that a visitor who saw the verdict is answer-blind.

**fix first**

## Checks for Claude Code

Obtain a new frozen candidate containing the parallel template/reason fixes, generated data and updated tests. Preserve the old pre-registration and record the later template change separately. On that integration checkout, with the registered external inputs available, run:

```
python -I samples/proof-microscope/tests/test_microscope.py
python -I samples/proof-microscope/tests/test_chain.py
```

Use the registered resource monitoring for builds and their children, retain the evidence, and report skipped source/browser checks explicitly. The snapshot test_chain.py:119 still expects stone-1.md; update it with the implementation. Confirm the new body contains the exact neutral conclusion/evidence questions and actual source pin. Ensure generated links respect the registered length ceiling without dropping metadata or questions.

Compare the M1 reason with Sernau SeedRepresentation.lean:317–332, especially hF at 324 and h_one at 325–328. Check original C30/C37 reasons before attributing imported text to those reviews. Keep historic quotations verbatim and new limitations separately attributed. Validate both reasons independently where a node has two verdicts.

Open representative generated links in GitHub's signed-in draft composer: riemannHypothesis, enoughInjectives, a long private statement and oddClassBound._proof_3. Verify template selection, no automatic earned-stone label, full name, actual source/edition pins, Unicode, source context, honest missing-statement fallback, unanswered scope/conclusion/evidence prompts and absence of summaries/verdicts/reasons in the body. Close drafts without submitting. If using an unexposed entry path, inspect that path before revealing answers and verify the exposure field also permits yes or unsure.

## Unfinished verification and uncertainty

The reading review and requested exact proposal are complete. No project code, tests, builds, Git commands, downloads or live issue submission were performed in this review. The original review bodies, external export/index, all label-source documents, commit timing, full browser behavior and GitHub composer behavior remain unverified. The prior screenshot observations carry forward inspection of the same frozen images; they are not new browser results. The result report preserves the initial P6 failure. Resource evidence for every build is not supplied. No publication or merge was performed.

