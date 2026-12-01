# Draft release notes: v0.2.0

Draft, 2026-12-01. No tag or release has been created. Paste the title and the notes into GitHub's
release form.

**Release title:** v0.2.0: the RH spine, cuts Lean's kernel accepts, and a catalogue

**Release notes:**

```
Questions you can now ask a huge proof without building it, and answers you can check.

- **Routes and reading lists.** What a theorem needs and by which route. To trust what `riemannHypothesis` *says*, you read 2,448 definitions. The same 2,448 come out identical from the challenge export made from a file that imports only Mathlib; the matching expectation for the other four theorems was not held (three auto-generated binder names differ).
- **The spine.** On the Lean RH proof, one step below the theorem, `rhOfAll` has 96.5% of the 1,468,389 declarations under it. This is dependency structure, not a mathematical argument.
- **Kernel-ready cuts.** Six small theorems cut out of two exports, three of them from inside the RH proof, each at most about 1% of the declarations. Both nanoda and Lean's own kernel accept all six. No cut of `riemannHypothesis` itself has been kernel-checked.
- **The catalogue.** Two shelves, 16 items, each with its fingerprint, any checks run on it, and where copies are. Four of its six pre-written expectations held.
- **A stricter stone rule.** A stone now counts only when another person has checked it. By that rule the project has none yet. The first one could be yours: STONES.md.
- **Proof Microscope.** Look inside the Odd Ladder's proof level by level (in the repository; not yet a web page).

Known limit: the portable fingerprints are stable when an export is renumbered, but not between exports with different contents, because exports do not keep the names of bound variables. Found after the work above and written up on the clause-watch-rehearsal branch, which is not part of this release.

Everything here was run by one person on one PC. None of it judges the mathematics.

Nobody carries the mountain. Everyone carries a stone.

Built with AI help (Claude, Anthropic; Codex, OpenAI), as CONTRIBUTORS.md says.
```
