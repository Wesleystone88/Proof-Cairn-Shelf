# Proof-Cairn-Shelf

![A cairn of stones marked with maths symbols, with hikers adding stones (illustration made with AI)](docs/img/hero.jpg)

*Nobody carries the mountain. Everyone carries a stone.*

**A shared, checkable workshop for huge formal proofs. Bring your compute; the shelf holds
the pieces; Lean is the judge.**

Some formal proofs are too big for most people to build. The Lean proof of the Riemann
Hypothesis exports to a 61.6 GB file. The shelf reads such a file once, answers questions
about it in minutes, names every answer by its fingerprint, and gives credit to everyone who
checks one.

| | |
|---|---|
| Idea | Timothy Wesley Stone Underwood ([@Wesleystone88](https://github.com/Wesleystone88)), dated **2026-11-26** |
| Written with | Claude (Anthropic); see [Credit and AI use](#credit-and-ai-use) |
| Try it | [The Odd Ladder](https://wesleystone88.github.io/Proof-Cairn-Shelf/ladder/): watch Lean check 27 small facts, one move at a time ([the Lean file and scripts](samples/ladder/)) |
| Help | [Lay a stone](STONES.md): the first one takes about 15 minutes |
| License | Apache-2.0 (earlier versions MIT); see [License](#license) |

## How it works

```mermaid
flowchart TB
  E["A Lean export file<br/>for example the RH proof, 61.6 GB"] --> read
  subgraph read ["1 · Read it once"]
    I["The index<br/>two builders, one fingerprint"]
  end
  subgraph ask ["2 · Ask, in minutes"]
    P["Path finder<br/>what a theorem needs,<br/>and by which route"]
    R["Reading list<br/>the declarations<br/>behind a statement"]
    SP["Spine<br/>the steps every<br/>route must pass"]
    C["Kernel-ready cuts<br/>only what a<br/>checker needs"]
    F["Axiom footprint<br/>where each<br/>axiom enters"]
  end
  I --> P & R & SP & C & F
  subgraph keep ["3 · Keep every answer"]
    SH["The shelf<br/>each piece named<br/>by its fingerprint"]
    CA["The catalogue<br/>many shelves, one list"]
  end
  P & R & SP & C & F --> SH
  SH --> CA
  subgraph check ["4 · Record the check"]
    O["Human check<br/>another person"]
    A["AI rerun or blind answer<br/>different lanes and model makers"]
    K["Kernel or script<br/>machine evidence"]
    H["Human cairn"]
    IAI["AI cairn"]
  end
  CA --> O & A & K
  O --> H
  A --> IAI
```

The table below links each result to its evidence. Contributor-run kernel and script checks retain their recorded outcomes.

**Human stones: 0 · AI stones: 14** (14 December 2026). [AI records](AI-CAIRN.md) · [Human credit](CONTRIBUTORS.md)

![Poster: contribute, identify, analyze, reduce, verify, preserve (illustration made with AI)](docs/img/poster.jpg)

The poster shows the whole plan. The table below shows what is done so far.

The rules underneath, from [FRAMEWORK.md](FRAMEWORK.md), which also says what would show the idea wrong (the falsifiers, §16):
- **Every piece is named by its fingerprint** (SHA-256), so it doesn't matter who holds it.
- **Anyone brings compute at their own size.** Big machines build; laptops ask and check.
- **Nobody has to be trusted.** A "found it here" answer is checked by pointing at the spot. A
  "not anywhere" answer is checked by two independent runs agreeing byte for byte. Anything
  that matters goes back to Lean.
- **Expectations are written down before a run**, and results that miss them are published
  too.

## Where it stands

Everything below was measured on the real RH export unless it says otherwise. Each row
links its evidence.

| Piece | What it showed | Status | Evidence |
|---|---|---|---|
| The index | The 61.6 GB export as tables of numbers that rebuild it byte for byte. A Python and a C builder give the same fingerprint, `5a4ed377…`. The C builder was written from INDEX.md, though not as a clean-room build | Built | [stage4-compiled-real.md](results/stage4-compiled-real.md), [INDEX.md](INDEX.md), [notes](results/stage4-compiled-notes.md) |
| First measurement | From `riemannHypothesis`: 1,468,389 of 1,468,418 declaration lines reached; the axioms are exactly `propext`, `Classical.choice` and `Quot.sound`, with no `sorryAx` | Held, as pre-registered | [stage4-reductor-first.md](results/stage4-reductor-first.md) |
| Five-theorem count | 1,484,729 constants, the same as Rubinstein's published count. The prediction was written first, but not blind | Matched | [stage4-five-roots.md](results/stage4-five-roots.md) |
| Path finder | What a declaration needs, and one shortest route to each part | Built; matches the Odd Ladder answer key | [pathfinder-ladder.md](results/pathfinder-ladder.md) |
| Readable routes | Each hop labelled "via statement" or "via proof", with Lean's helper names folded in: 1,484,704 constants become 1,011,448 names | Built | [readable-routes-examples.md](results/readable-routes-examples.md) |
| Reading list | The tool lists 2,448 declarations behind the statement of `riemannHypothesis`. That is an upper bound under its rules, not the smallest possible list: 2,064 definitions, 2 axioms, 357 inductive blocks, 22 opaques and 3 quotient entries | Built | [reading-list-rh.md](results/reading-list-rh.md) |
| Statement check | The solution export compared with the challenge export, which is made from `Challenge.lean`, a file that imports only Mathlib (downloaded, not built here). All 2,448 declarations on that list came out identical. Expectation (d), the same for the other four theorems, was not held: the three differences are one auto-generated binder name each, which contains the name of the module it was made in. It checks what the statements say, not any proof | (a) to (c) held; (d) not held | [challenge-statement-check.md](results/challenge-statement-check.md) |
| Arena rehearsal | Both builders agree on all 237 Lean Kernel Arena tests. Two valid tests are refused by the format: a known limit | Done | [arena-rehearsal.md](results/arena-rehearsal.md) |
| Spine | For each declaration, which other declarations every route from the top down to it must pass through. On the Odd Ladder, deleting each of the 40 declarations in turn matched the tree | Held on the ladder | [spine-ladder.md](results/spine-ladder.md) |
| RH spine | One step below `riemannHypothesis`, `rhOfAll` has 1,417,175 of the 1,468,389 declarations under it (96.5%). Brute force matched on the three largest regions, which are nested. A region is structure, not a mathematical argument | Held, as written beforehand | [spine-rh-record.md](results/spine-rh-record.md), [spine-rh.md](results/spine-rh.md) |
| Reading-list fingerprints | On the Odd Ladder: after renumbering the export, the reading list's portable fingerprint and all 58,031 declaration hashes were unchanged. **Known limit, found later:** they are not stable between exports with different contents, because an export does not keep the names of bound variables ([clause-watch-rehearsal.md](results/clause-watch-rehearsal.md)). **The shelf now has two fingerprints:** *strict*, the default, and *binder-blind* (`--binder-blind`), which ignores the names and kinds of bound variables. In a comparison made after the fact, all 9,223 declarations the Ladder and RH exports share match binder-blind (7,362 match strict). The limit: binder-blind cannot tell an explicit binder from an implicit one, which matters to anyone who calls the declaration, and a match says the syntax is the same, not that the words are right ([fingerprint-binder-blind.md](results/fingerprint-binder-blind.md)) | Held for renumbering only | [reading-list-fingerprints.md](results/reading-list-fingerprints.md) |
| Kernel-ready cuts, ladder | Three cuts, each under 1% of the export; nanoda accepts them | Held | [ladder-cut.md](results/ladder-cut.md) |
| Kernel-ready cuts, inside RH | Three smaller theorems (infinitely many primes, √2 irrational, Euler's identity), 0.19% to 1.03% of the declarations; nanoda accepts each | Held | [rh-inner-cut.md](results/rh-inner-cut.md) |
| Lean's own kernel on the cuts | `leanchecker` accepts all six cuts and rejects the doctored controls. No cut of `riemannHypothesis` itself has been checked by any kernel | Done | [cuts-leanchecker.md](results/cuts-leanchecker.md), [the first RH cut](results/stage4-cut-export.md) |
| Catalogue and cairns | Two shelves, 16 items. Four of six expectations held; two did not. Catalogue standing at this pin: 14 items are checked by their maker, 1 is waiting and 1 is a file supplied from outside. The six cuts read LEAN-CONFIRMED, after their maker ran Lean’s kernel; the cut of `riemannHypothesis` itself is not checked | Version 0 | [stage5-v0.md](results/stage5-v0.md), [CATALOG.md](CATALOG.md), [cairn page](cairns/Wesleystone88.md) |
| A named theorem inside RH | `riemannHypothesis` depends on `corGK`, which is conditional: it proves `CorGK` only given `PropGK`. A dependency map, not a check of the mathematics | Mapped | [corgk.md](results/corgk.md) |
| Proof Microscope | A page for looking inside a proof, level by level: the Odd Ladder, and [the main chain of the Riemann Hypothesis proof](https://wesleystone88.github.io/Proof-Cairn-Shelf/rh/) in L. Sernau's readable edition (47 of 216,559 declarations; a map, not a check). Ladder tests 15 of 15, chain tests 14 of 14. The ladder view is not published as a web page | Built | [REPORT.md](samples/proof-microscope/REPORT.md), [microscope-rh.md](results/microscope-rh.md) |
| Axiom footprint | For every declaration, which axioms it rests on and where each one enters. `riemannHypothesis` rests on exactly `propext`, `Classical.choice` and `Quot.sound`, as pre-registered, but that was measured before by another walk, so it is not blind. It is a map, not a check of any proof | Held, as pre-registered | [footprint-rh.md](results/footprint-rh.md) |

**What is on each shelf,** with fingerprints, checks and copies: [CATALOG.md](CATALOG.md).

**Blind round 1:** 45 salted commitments are published and waiting for an outside answerer
([OUTSIDER.md](OUTSIDER.md)).

## Take part

- **Lay a stone.** Rebuild the ladder and post its fingerprint: [STONES.md](STONES.md). Credit
  is named, in [CONTRIBUTORS.md](CONTRIBUTORS.md).
- **Be the outsider** in a blind round: [OUTSIDER.md](OUTSIDER.md).
- **Be Runner B** in Experiment 1 (FRAMEWORK.md): two people on two machines answer the same absence question about the RH export and compare fingerprints.
- **Open an issue** if you know a system that already does this (we would rather join it than
  rebuild it), have a machine and an afternoon, or have a different tool that could answer
  the same question a different way.

## Run it yourself

Python's standard library only, with no network and no Lean:

```
python -I tests/run_all.py
python -I tests/run_stage2.py
python -I tests/run_stage3.py
python -I tests/run_stage3b.py
python -I tests/run_stage4.py
python -I tools/shelf.py --store _shelf demo-s2 --contributor you --machine your-label
```

If your `demo-s2` answer hash is `3fe4b7653c216e2eec658c2652a7ccc81fd3af0350cedef5b95a37839636245c`,
your machine produced the same bytes. Please open an issue with your result either way.

## How it got here

| Stage | When | What it showed | Plan | Results |
|---|---|---|---|---|
| 1. Local MVP | 26 Nov | 20 of 20 tests, plus 4 extra checks, on three machines. The same absence answer came out byte for byte on Linux and Windows; the same operator ran every run, so it counts as cross-machine, not replicated. The first run failed one test ([history](results/mvp-history.md)) | [MVP.md](MVP.md) | [mvp-results.md](results/mvp-results.md), [PC](results/mvp-results-pc.md), [Windows](results/mvp-results-windows.md), [cross-machine-s2.md](results/cross-machine-s2.md) |
| 2. Path receipts | 26 Nov | A claim about a Lean export is backed by a short trail of lines. 7 of 7 as pre-registered; all five kinds of forged trail caught; agrees with export-audit. Known limit: a trail through an id defined twice fools the trail checker, so a whole-file "no id twice" check stands behind it | [STAGE2.md](STAGE2.md) | [stage2-results.md](results/stage2-results.md) |
| 3. Full size | 26 to 27 Nov | On the real RH export, all 32 field answers matched and every receipt checked out, reading at most about 1% of the file per field. One expectation failed; stage 3b showed the checker caused it, not the file | [STAGE3.md](STAGE3.md) | [stage3-rh.md](results/stage3-rh.md) |
| 3b. Order | 27 Nov | Every id in order and nothing used before it is defined: 0 forward references among 2.2 billion, two tools agreeing | [STAGE3B.md](STAGE3B.md) | [stage3b-order.md](results/stage3b-order.md) |
| 4. Read once | 27 to 30 Nov | The index, the first measurement and the five-theorem count (above) | [STAGE4.md](STAGE4.md) | [stage4-compiled-real.md](results/stage4-compiled-real.md) |

The nightly logs are in [results/](results/).

## The name

A **cairn** is a pile of stones built by many travelers, one stone each. Nobody owns it,
anyone can add to it, and it shows the next person the way. The **shelf** is where the
pieces are held. Named Proof-Cairn-Shelf on 2026-11-26.

The project's working name was "Proof Shelf". Code identifiers and fixture labels
(`proof-shelf-mvp stage1`, `proof-shelf fixtures/mvp v1`) keep that name on purpose: they are
part of existing fingerprints, and renaming the project must not change any piece's
fingerprint (FRAMEWORK.md, P1).

## Credit and AI use

The idea is Timothy Wesley Stone Underwood's. The framework, the tools and most of the text
were drafted by Claude, an AI model made by Anthropic (the framework by Claude Opus 5.5),
working with him, and he reviewed them. The Proof Microscope's page was written by Codex, an AI
model made by OpenAI, which also reviewed some tool drafts. Claude is credited as co-author here and on the commits. MVP.md and the Proof Microscope
spec were written by Timothy with ChatGPT (OpenAI). Copyright is held by Timothy, because under
current US Copyright Office guidance an AI can't be an author. Everyone else who lays a stone
is named in [CONTRIBUTORS.md](CONTRIBUTORS.md).

Related work by the same author:
[My-RH-proof](https://github.com/Wesleystone88/My-RH-proof) and its
[export-audit](https://github.com/Wesleystone88/My-RH-proof/tree/main/tools/export-audit)
tool, which is meant to be the first tool on the shelf.

## License

From 2026-11-27 the shelf is licensed under the **Apache License 2.0**
([LICENSE](LICENSE)), the same license Lean and Mathlib use. Anyone may use, change and share
it, including commercially. Anyone who passes it on must keep the [NOTICE](NOTICE) file,
which carries the credit, and must mark the files they changed.

Versions up to commit `c42bca6` were released under the MIT License, and those copies stay
MIT.

Ideas that are written down but not yet shown are dated in [ideas/LEDGER.md](ideas/LEDGER.md)
by their fingerprint only; see [ideas/README.md](ideas/README.md).
