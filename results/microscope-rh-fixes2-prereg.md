# Pre-registration: Codex's must items on the Microscope's RH page

9 December 2026, Claude Code, for hub memo 20261208-010 (step 4: apply Codex's must items). Written, committed and
pushed before the chain data is rebuilt and before any test runs on these changes. Not edited afterwards.
`results/microscope-rh-prereg.md` and `results/microscope-rh-fixes-prereg.md` are historical and stay as they are;
this is a later change, with its reason: Codex's review of the 8 December snapshot (BATCH-20, "fix first", three must
items) came back after the first two fixes were pushed (`7b7f244`).

## What changes

- **M1.** The restatement of `New.GaloisRep.exists_galRep_charpoly_eq_of_forall_embedding` shows a separately
  attributed limit beside it: Codex's own proposed words, copied unchanged from its review, naming the hypothesis
  `hF` that the restatement leaves out, with a link to the Lean lines (SeedRepresentation.lean 324 to 328 at Sernau
  `72fead10`) and to the review. We read those lines: 324 is `hF`, 325 to 328 are `h_one` with the joined filter.
  Dot's text is unchanged.
- **M2.** Each "check this step" body names the repository and commit its own statement comes from. For
  `enoughInjectives` that is Mathlib at `56a005855ea17e0b0958f73ec801ae140b0a1679`; the Sernau edition is a separate
  field. For Sernau's own declarations the edition field says "same".
- **M3.** `step-check.md` and the generated body are replaced together by Codex's proposed text: a statement that the
  report is a check and not a stone award, a question whether the visitor had seen any summary, label, verdict or
  reason (recorded, not assumed absent), what was checked, what the statement says, whether it follows, the evidence,
  what was left unchecked, AI help and credit. The template's `labels` is empty. The body adds the note that the
  statement is a fragment. Codex's file name `check-proof-step.md` is not used: hub memo 010 names `step-check.md`.
- Codex's reviews of this page are copied unchanged into `results/codex-reviews/batch-20/`.
- Not done, listed for Timmy (they need a decision, or are not text changes): a separate source-only entry that
  shows no summary before the visitor writes; the plain-words changes to the page (trunk selection rule, what a
  stone is, "quoted AI summary" labels); pinning the restatement sources and the PDFs; links from the page to
  the pre-registration and result; the live GitHub composer check.

## Inputs, fixed now

| Input | Pin |
|---|---|
| Index, export, sources, module list, earlier reviews | as in the two earlier pre-registrations |
| `results/codex-reviews/batch-20/template_and_reasons.md` (the limitation's words) | sha256 `65d6ba9a19b48b7f55846c63c398cc4d10aa9188c2dd606fdb4bf1115efe6d1f` |
| The other four BATCH-20 files in that folder | `DONE.md` `911f99ee…c473b4`, `fidelity.md` `acbb5035…c0608`, `prereg_plain_words.md` `ee211e3b…f3502`, `standing_invitation.md` `f6d24291…c290eb` (CRLF changed to LF, as for the earlier reviews) |

## Expected, and how each would fail

| | Expected | Fails if |
|---|---|---|
| G1 | All 47 links: `template=step-check.md`, keys template, title, body only; every body holds the intro, all the questions listed in `tests/test_chain.py` (`QUESTIONS`) and the commit; every link is at most 7,500 characters (statement left out where needed, never a question or a pin) | any is longer, or a question or the pin is missing |
| G2 | Each body's source repository and commit are those of that node's own source link; `enoughInjectives` names `leanprover-community/mathlib4` at `56a00585…`; the edition line is "same" for Sernau's own nodes | any differs |
| G3 | No label, restatement, Codex verdict or Codex reason in any body | any is |
| G4 | The `limit` text is exactly Codex's quotation at the review line it names, shown for that one restatement only, and the page shows it with both links | it differs, is shown elsewhere, or is not shown |
| G5 | Against the data of `7b7f244`, only `check_url`, `check_has_statement`, the one `limit`, and the input and tool fingerprints differ | any other field differs |
| G6 | Building twice gives identical bytes | one byte differs |
| G7 | Chain tests, ladder tests and the quick checks pass | any fails |

How many links keep their statement is not predicted; the new body is longer, so some may lose it.
The issue link has still not been tried on GitHub; Codex asked for that, and it needs a signed-in session.
