# Batch 20 C39: exact template and reason priorities — untested

This answers item 6 of the revised tasks/BATCH-20.md. Source is snapshot-dec15 after/ at 64bb09a319650d943f5fe2b37bfc100caf850fd5. The announced parallel changes are not in that snapshot and are not reviewed as implemented. This proposal changes no project files.

## Exact proposed template

Proposed repository destination: .github/ISSUE_TEMPLATE/check-proof-step.md. Use the text below, including the empty labels field: opening a report must not automatically award or imply an earned stone. The {{...}} fields are substitutions made by the link builder, never suggested answers. When body= is supplied in the GitHub URL, generate the entire body below; do not assume the template body will be merged with a replacement body. This is a proposed behavior to verify in the live composer, not a claim about an observed GitHub session.

```markdown
---
name: Check a proof step
about: Record your own reading and evidence for one pinned declaration
title: ''
labels: ''
assignees: ''
---

This is a report of a check, not an award of a stone. Please report what you found, including uncertainty or disagreement. A copied statement or an AI answer alone is not a check.

**Step (full declaration name):**
{{FULL_NAME}}

**Source repository and commit:**
{{SOURCE_REPOSITORY}} at {{SOURCE_COMMIT}}

**Source lines:**
{{SOURCE_URL}}

**Proof edition repository and commit (if different):**
{{EDITION_REPOSITORY_AND_COMMIT_OR_SAME}}

**Statement fragment:**
```lean
{{STATEMENT_FRAGMENT}}
```

This is a source fragment. Earlier variables, assumptions, notation and definitions may be needed to read it. They are in the linked source. If no statement was copied, or it was too long for the link, use the source link and explain what you located. Do not guess a missing statement.

## Your own reading

**Before writing this report, had you seen any summary, label, verdict or verdict reason for this step, here or elsewhere?**
Yes / No / Unsure. If yes, say what you saw and when.

**What did you check?**
Statement meaning / One proof step / Whole declaration / Other (describe).

**What does the statement say in your own words?**
Separate the assumptions from the conclusion. Say which definitions or earlier context you needed. Mark any part you could not interpret.

**Does the claimed conclusion follow from the stated assumptions and the proof or preceding step you examined?**
Supported within the scope I checked / I found a gap or mismatch / I could not determine.
Explain your reasoning. Identify the exact source lines, definitions or proof transition you examined. A dependency line in a map alone does not establish this.

**What evidence supports your report?**
List the files and pinned revisions you opened. If you ran a checker, give its name and version, the exact command, exit result and relevant output or a link to it. If you only read the source, say so. Do not paste secrets or private paths.

**What did you leave unchecked or remain unsure about?**

**Operating system (if you ran anything):**

**Did AI help? Which tool, and how? What did you check yourself?**

**Credit me as:**
A name, a handle, or no credit.
```

## Link and page requirements

- **MUST M2 control:** SOURCE_REPOSITORY and SOURCE_COMMIT come from the node's own pinned source URL. enoughInjectives uses leanprover-community/mathlib4 at 56a005855ea17e0b0958f73ec801ae140b0a1679. Sernau's proof edition is a separate field. See chain_data.py:137 for the current hard-coded pin.
- **MUST M3 control:** change both template= and the generated body in chain_data.py:132–155. The frozen tests at tests/test_chain.py:119 require stone-1.md; revise that assertion with the implementation. Require the new body to contain the conclusion/evidence questions, not our answer. Preserve the 7,500-character ceiling registered at preregistration:43–45; if needed, omit the fragment and substitute its pinned source link and an explicit reason. Never truncate the questions or pin.
- Insert only name, source pin/link, edition pin, source fragment and factual availability/scope notices. Do not insert Dot's text, Codex's verdict/reason, labels, an expected result or instructions pointing to a preferred answer. Keep initial choices unselected.
- The public explanation page should still show honest verdict reasons. For an unexposed check, offer a separate source-only entry before summaries, labels and verdicts are revealed. The source-only view must not ship a suggested explanation into the visible draft. Record prior exposure; a template cannot erase knowledge. A visitor who has seen a verdict can still submit a useful check, labelled as exposed rather than answer-blind. The frozen page renders answers at microscope.js:218–227.
- “Whether it follows” must have a declared scope. A header-reading report is not a whole-proof verification. The template lets the visitor say “could not determine” without inventing a result.
- No separate action to submit an issue is authorized by this review. Claude Code should inspect drafts and close them without submitting during validation.

## Which reasons should appear first

All “matches with a difference” entries need a visible reason alongside the verdict. A generic warning hides what the difference is. Reasons must be attributed to the original C30/C37 review and linked to its public evidence; the supplied snapshot contains verdict words and hashes, not those original review bodies. The following priority is a new editorial recommendation from the frozen statements, not a purported recovery of those missing reviews.

1. **exists_galRep_charpoly_eq_of_forall_embedding — first, MUST M1.** Source: sources/grh/src/Lib/GaloisRep/Main/SeedRepresentation.lean:317–332, especially 324–328. Proposed visible limitation: “The quoted summary leaves out a hypothesis on F: hF requires pure (placeOfEmb (ε.comp (algebraMap E Ω))) ≤ F. Its per-embedding representations are required to satisfy the stated local condition eventually on the combined filter written in h_one, not without that scope. Read these hypotheses together with the conclusion. This is a reading comparison, not a proof check.” This preserves the exact condition instead of guessing an informal equivalence for filter order. Link the exact lines. after/results/microscope-rh.md:48–50 independently identifies this difference as consequential.
2. **exists_rep_of_cuspidal_type; exists_rep_of_free_weight.** SeedRepresentation.lean:822–845 and SplitCase.lean:463–482. Expose the distinction between eventual characteristic-polynomial equality and the conditional local conclusion. The latter is guarded by exclusion of the exceptional places (w' and star w', or u and star u). Do not let a short reason turn it into an unconditional promise. These are C30 “matches with a difference” entries.
3. **exists_padicRep_of_pel; Model.exists_galois_rep; exists_padicRep_of_cuspidal_type_at_embedding.** SeedRepresentation.lean:514–527, Lib/Shimura/Eigenspace.lean:689–701, and SeedRepresentation.lean:682–702. Explain occurrence of prescribed jumps versus exact equality, and a polynomial annihilating an operator versus equality with its characteristic polynomial. The pinned PEL endpoint says OccursIn, while the stronger assembly theorem says Eq. The middle node's original review reason should be imported, not reconstructed from a verdict word. The single-embedding node is marked “matches,” but benefits from this nearby contrast and an explicit scope note.
4. **exists_mFoldTwist_hasDenominatorsLe; exists_isRegularFamily.** FitTwistsExist.lean:475–481,517–518. Explain one chosen twist at a fixed prime/isomorphism versus a family indexed by PrimePadicIso; identify the exact bound's scope. These C30 summaries contain technical budget language and damaged formatting. Preserve historical quotes, adding the original reason separately.
5. **integral_forms_long; exists_hasSmallRatios_heightLe_liftDeterminant_div; heightLe_liftDeterminant_ratio.** LongForms.lean:214–217,139–142 and New/OneLift/LiftVolumeHeight.lean:729–732. The first header uses IndexLe and CovolumeLe; the second quantifies one family and then all j in its range. Show what the original reviews said about these predicates and the determinant normalization. “Matches” must not imply the page independently expanded their definitions.
6. **exists_length_shaOdd_le; exchange_identity; nonempty_universalFamily; exists_isCoefficientSystem; exists_place_above_ne.** Every one has a C37 difference in data/rh-main-chain.json:1. Show its actual reason as well. Particularly keep the odd cocycle-module/quotient distinction explicit and preserve the source's precise conditions rather than relying on a topic label.

For all nodes, show “No separate reason available in this snapshot” when that is the truth; do not fabricate a favorable explanation. For nodes with two verdicts, retain both review identities and separate reasons. “Matches” should read as an AI comparison with the quoted Lean text, with scope and date, not as an independent mathematical check. The edition's machine-check claim must remain separate.

## Validate the parallel fixes

Before treating either announced change as complete, obtain a new frozen revision with the template, generated data, reason provenance and tests together. Decode sample URLs, inspect their bodies, and check the actual signed-in GitHub draft without submitting. Confirm no earned-stone label is pre-applied, no expected answer is in any body, exposure is recorded, and the public reason for M1 names its hypothesis. The original pre-registration remains historical; document the later template change and its reason in a new result/addendum, without rewriting the old registration.

