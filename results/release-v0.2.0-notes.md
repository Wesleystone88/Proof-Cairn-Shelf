# Draft release notes: v0.2.0

Draft, 2026-12-01. No tag or release has been created. v0.1.0 was never published; its notes are folded
in here, so this would be the first release. Paste the title and the notes into GitHub's
release form.

**Release title:** v0.2.0: one index, the RH spine, cuts Lean's kernel accepts, and a catalogue

**Release notes:**

```
The first citable release of Proof-Cairn-Shelf: questions you can ask a huge proof without building it,
and answers you can check.

- **The index.** pcs-index/1: a 14.5 GB index of Andrew Sutherland's 61.6 GB lean4export export of the Lean RH proof. It rebuilds the original export byte for byte. Two builders, one in Python and one in C, give the same fingerprint, 5a4ed377…. Both are by the same author (with AI help), so this is a match, not yet an independent replication.
- **The first measurement.** From `riemannHypothesis`, the path finder reaches every declaration but the last 28 of 1,468,418, and the axioms reached are exactly propext, Classical.choice and Quot.sound, as predicted in advance.
- **An outside number matched.** From all five headline theorems it reaches 1,484,729 constants: the number Rubinstein published for what the theorems depend on. The prediction was written first, but it was not blind.
- **Blind round 1.** 45 sealed commitments published, waiting for an outside answerer (OUTSIDER.md).
- **The Odd Ladder.** 27 theorems, 106 moves, no Mathlib, every move watchable: https://wesleystone88.github.io/Proof-Cairn-Shelf/ladder/
- **Routes and reading lists.** What a theorem needs and by which route. For the statement of `riemannHypothesis`, the tool lists 2,448 declarations behind it: an upper bound under its rules, not the smallest possible list (2,064 definitions, 2 axioms, 357 inductive blocks, 22 opaques and 3 quotient entries). The same 2,448 come out identical from the challenge export made from a file that imports only Mathlib; the matching expectation for the other four theorems was not held (three auto-generated binder names differ).
- **The spine.** On the Lean RH proof, one step below the theorem, `rhOfAll` has 96.5% of the 1,468,389 declarations under it. This is dependency structure, not a mathematical argument.
- **Kernel-ready cuts.** Six small theorems cut out of two exports, three of them from inside the RH proof, each at most about 1% of the declarations. Both nanoda and Lean's own kernel accept all six, so the catalogue reads them LEAN-CONFIRMED, which here means checked by their maker. No cut of `riemannHypothesis` itself has been kernel-checked.
- **The catalogue.** Two shelves, 16 items, each with its fingerprint, any checks run on it, and where copies are. Four of its six pre-written expectations held. Fourteen items are checked by their maker, one is waiting and one is a file supplied from outside.
- **A stricter stone rule.** A stone now counts only when another person has checked it. By that rule the project has none yet. The first one could be yours: STONES.md.
- **Proof Microscope.** Look inside the Odd Ladder's proof level by level (in the repository; not yet a web page).

Known limit: the portable fingerprints are stable when an export is renumbered, but not between exports with different contents, because exports do not keep the names of bound variables. Found after the work above and written up in results/clause-watch-rehearsal.md. A second, binder-blind fingerprint (`--binder-blind`) ignores those names and the binder kinds; strict stays the default. Binder-blind matched all 9,223 declarations the two exports share, in a comparison made after the fact; it cannot tell an explicit binder from an implicit one.

Everything here was run by one person on one PC. None of it judges the mathematics.

Nobody carries the mountain. Everyone carries a stone.

Built with AI help (Claude, Anthropic; Codex, OpenAI), as CONTRIBUTORS.md says.
```
