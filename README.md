# Proof-Cairn-Shelf

![A cairn of stones marked with maths symbols, with hikers adding stones (illustration made with AI)](docs/img/hero.jpg)

*Nobody carries the mountain. Everyone carries a stone.*

**A shared, checkable workshop for huge formal proofs. Bring your compute;
the shelf holds the pieces; Lean is the judge.**

| | |
|---|---|
| Idea dated | **2026-11-26** |
| Named | **Proof-Cairn-Shelf**, 2026-11-26 (working name: Proof Shelf) |
| Idea | Timothy Wesley Stone Underwood ([@Wesleystone88](https://github.com/Wesleystone88)) |
| Framework written by | Claude (Anthropic; Claude Opus 5.5), with Timothy Wesley Stone Underwood |
| Status | Framework, local MVP (stage 1), path receipts (stage 2), full-size tools (stage 3: 32 of 32 field answers matched on the real RH export), stage 3b (every id in order, nothing used before it is defined, confirmed by two tools). Blind round 1: our commitments published. Stage 4: the index of the real export is done (layout in [INDEX.md](INDEX.md); two builders, same fingerprint `5a4ed377…`); its last step, the reductor's first measurement, has been run ([results/stage4-reductor-first.md](results/stage4-reductor-first.md)). The path finder matches the Odd Ladder answer key ([results/pathfinder-ladder.md](results/pathfinder-ladder.md)). |
| Compiled builder | On the real RH export, the compiled index builder's fingerprint equals the Python reference's ([results/stage4-compiled-real.md](results/stage4-compiled-real.md)). |
| License | Apache-2.0 from 2026-11-27 (see [License](#license)); earlier versions MIT |

## Try it: the Odd Ladder

Watch Lean check 27 small facts, one move at a time:
**[the Odd Ladder](https://wesleystone88.github.io/Proof-Cairn-Shelf/ladder/)**. The Lean file
and the scripts that made the page are in [samples/ladder/](samples/ladder/).

## Want to help? Lay a stone

The first stone takes about 15 minutes: rebuild the ladder and post its fingerprint. See
[STONES.md](STONES.md).

## The name

A **cairn** is a pile of stones built by many travelers, one stone each. Nobody owns it,
anyone can add to it, and it shows the next person the way. The **shelf** is where the
pieces are held. Together: everyone adds a piece, and the pieces stay where anyone can
find and check them.

The project was written under the working name "Proof Shelf". Code identifiers and
fixture labels (`proof-shelf-mvp stage1`, `proof-shelf fixtures/mvp v1`) keep that name on
purpose: they are part of existing fingerprints, and renaming the project must not change
any piece's fingerprint (FRAMEWORK.md, P1).

## The problem

Some formal proofs, like the Lean proof of the Riemann Hypothesis, are too big
for most people to build. Only those with very large machines can. Everyone
else works from a giant export file and writes their own one-off script for
every question. The answers end up scattered across repos and chat threads,
and nobody can tell which ones were checked.

## The idea

![Poster: contribute, identify, analyze, reduce, verify, preserve (illustration made with AI)](docs/img/poster.jpg)

Build one shared **shelf**:

- **Everything is a piece**: build products, exports, indexes, questions,
  answers.
- **Every piece is named by its fingerprint** (SHA-256). It doesn't matter
  who holds a piece, because the piece proves what it is.
- **Anyone brings compute at their own size.** Big machines build; laptops
  run questions and check answers.
- **Nobody has to be trusted:**
  - *receipt answers* ("found it, here") are checked by pointing at the spot;
  - *absence answers* ("not found anywhere") are checked by two independent
    runs agreeing byte for byte;
  - anything that matters goes back to **Lean**, the only judge of truth.

```mermaid
flowchart TB
  A["Big machine<br/>runs the full build"] --> S
  B["Laptop<br/>runs scans and questions"] --> S
  C["Graph builder<br/>extracts who uses what"] --> S
  S["Shared shelf<br/>every piece named by its fingerprint"] --> L
  L["Lean re-checks<br/>nobody needs trusting"]
```

## Read the framework

**[FRAMEWORK.md](FRAMEWORK.md)** has the whole design:
- the principles;
- the kinds of pieces and the manifest format;
- the roles and the lifecycle;
- the verification levels (VOID / SINGLE-RUN / POINT-CHECKED / REPLICATED /
  LEAN-CONFIRMED / DISPUTED);
- the trust table;
- how work splits;
- storage and versions;
- the v0.1 experiment;
- the pre-registered falsifiers;
- the prior art.

## Local MVP: stage 1 (built 2026-11-26)

Before touching the 61 GB export, the bookkeeping was tested on tiny files.
[MVP.md](MVP.md) is the spec, by Timothy with GPT, with Claude's revision notes at the end.

- **20 of 20 acceptance tests pass, plus 4 extra checks**, on three machines:
  [results/mvp-results.md](results/mvp-results.md) (cloud workspace, Linux),
  [results/mvp-results-pc.md](results/mvp-results-pc.md) (a Linux VM on Timothy's PC) and
  [results/mvp-results-windows.md](results/mvp-results-windows.md) (native Windows).
  The first run failed one test, and the fix is logged in
  [results/mvp-history.md](results/mvp-history.md).
- **Cheap receipts work.** Checking two receipts in a 50,000-line file read **2 of 159
  pages**, because every page has its own fingerprint.
- **The same absence answer came out byte for byte on all three machines**,
  Linux and Windows ([results/cross-machine-s2.md](results/cross-machine-s2.md)). The
  Windows result matched the hash written down before it ran. The same operator ran
  every run, so it is labelled cross-machine, not REPLICATED.

Run it yourself. It uses the Python standard library only, with no network and no Lean:

```
python -I tests/run_all.py
python -I tools/shelf.py --store _shelf demo-s2 --contributor you --machine your-label
```

If your `demo-s2` answer hash is `3fe4b7653c216e2eec658c2652a7ccc81fd3af0350cedef5b95a37839636245c`,
your machine produced the same bytes. Please open an issue with your result either way.

## Stage 2: path receipts on a Lean export (2026-11-26)

[STAGE2.md](STAGE2.md) has the plan and its expectations, written before anything ran.

**The idea:** in a Lean kernel export, "declaration X opens field F" is backed by a
**breadcrumb trail**. That is the short list of export lines leading from X's line down to
the spot where the field is taken out of the structure, plus the lines that spell out the
names. A checker reads only those lines, by byte position, and checks that each crumb points
to the next.

Tested on export-audit's hand-built exports:
- **7 of 7 results came out as pre-registered**, on two machines
  ([results/stage2-results.md](results/stage2-results.md),
  [results/stage2-results-pc.md](results/stage2-results-pc.md)).
- **Trails are short.** Each was 11–12 lines, and checking two receipts read 7 of 29 pages.
- **Forgeries are caught.** All five kinds of forged trail were rejected: a renamed
  declaration, a dropped crumb, a crumb pointing elsewhere, a statement trail claimed as a
  proof, and the wrong field.
- **It agrees with an independent tool.** The new tool (`tools/lean_ops.py`) gives the same
  labels as export-audit, and they share no code.
- **A known limit, with its fix.** A trail through an id defined twice in the file fools the
  trail checker. A whole-file "no id twice" check (`duplicate_ids`) catches it. That check is
  an absence answer the receipts rest on, so on a real export it would need two runs that
  agree.

```
python -I tests/run_stage2.py
```

## Stage 3: the shelf at full size (2026-11-26, night)

[STAGE3.md](STAGE3.md) is the plan. The real-export expectations were written before
any real-export run.

**What was built:** a compressed page store, one-pass ingest of the 61.5 GB export, a
streaming tool that answers dozens of questions in one pass, a receipt checker for files
of any size, a second "no id twice" tool written in awk, an adapter for comparing against
export-audit, and `tools/serious_test.py`, which runs the whole real test with one
command.

**Tested on synthetic exports in the real format:**
- **13 of 13 tests pass**
  ([results/stage3-results.md](results/stage3-results.md)).
- **Exact answers.** Every answer matches the known truth, and every receipt checks out.
- **Agreement with export-audit.** The new tool agrees with export-audit on every
  opening. The only difference is a naming quirk that export-audit's 26 Nov wrapper
  already fixes.
- **Forgeries.** Forged receipts are rejected.
- **Speed.** The projected full-export pass is about 49 minutes, against 153 for the old
  pipe-bound scan.

```
python -I tests/run_stage3.py
```

### The first run on the real RH export (2026-11-27)

[results/stage3-rh.md](results/stage3-rh.md) has the full results.

**Setup:**
- **Right file.** The 61.5 GB export's hash matched the published one.
- **Time.** Ingest took 13.5 minutes, and one pass for all 39 questions took 48.5 minutes.

**Results:**
- **Fields.** **All 32 field answers matched**: 30 byte for byte against export-audit, and
  2 against the earlier scanner.
- **Receipts.** **Every breadcrumb receipt checked out**, reading at most about 1% of the
  file per field.
- **Forgeries.** Both receipts forged from real data were rejected.
- **The one failed expectation.** No id is defined twice, but expression ids were
  reported as "not increasing".

## Stage 3b: id order, and defined before use (2026-11-27)

[STAGE3B.md](STAGE3B.md) is the plan, written before its real-export run.

**Stage 3's one failed expectation was caused by the checker, not the file (confirmed below).**
lean4export numbers expressions from 0, but the checker started from "largest so far = 0",
so expression 0 looked out of order. Both tools are fixed.

**What stage 3b checks.** Every id in the real export is in order, and everything is
defined before it is used. That is the assumption every streaming answer rests on. Two
tools check it with different methods: `tools/order_check.py` and
`tools/alt/ordercheck.awk`.

**Results so far:**
- **7 of 7 engineering tests pass**
  ([results/stage3b-results.md](results/stage3b-results.md)). That includes lean4export's
  own example output.
- **The real-export run: every expectation held**
  ([results/stage3b-order.md](results/stage3b-order.md)). Two tools agreed byte for byte:
  - 1,065,214,335 expressions numbered from 0, with no gaps and none out of order;
  - 14,065,150 names and 21,604 levels numbered from 1;
  - 0 forward references among 2.2 billion checked.

  Stage 3's one failed expectation was the checker's starting value, not the file.
- **Blind round 1:** our 45 salted commitments are published
  ([results/blind-round-1.json](results/blind-round-1.json)). An outsider is needed:
  see [OUTSIDER.md](OUTSIDER.md).
- **Next: stage 4, speed.** Read the export once into a checked index, then answer from it in
  minutes ([STAGE4.md](STAGE4.md)).

```
python -I tests/run_stage3b.py
```

## Stage 4: read once, answer fast (started 2026-11-27)

[STAGE4.md](STAGE4.md) is the plan. Steps 1 and 2 are done:

1. **The layout, written first:** [INDEX.md](INDEX.md), format `pcs-index/1`. The export becomes
   tables of numbers (expression 12,345 is row 12,345). It keeps every link, and it keeps
   enough to **rebuild the export byte for byte**, which gives one strong whole-file check.
   The index's fingerprint is the SHA-256 of its `MANIFEST.json`, so two builders agree exactly
   when their fingerprints match.
2. **The Python reference builder** (`tools/index_build.py`) and a reader written from the
   spec alone (`tools/index_read.py`). **9 of 9 tests pass**
   ([results/stage4-results.md](results/stage4-results.md)):
   - every sample and synthetic export rebuilds byte for byte;
   - the fingerprint is the same from the file and from shelf pages of any size;
   - field answers equal the generator's truth and stage 3's `lean_stream.py`;
   - every broken input is refused with the rule it breaks.

**The compiled builder matched:** written from INDEX.md (not a clean-room build,
[notes](results/stage4-compiled-notes.md)), it gave the same fingerprint on the real export as
the Python reference ([results/stage4-compiled-real.md](results/stage4-compiled-real.md)).

**The five-theorem count:** walking from all five headline theorems reaches 1,484,729 constants, the same as Rubinstein's published number. The prediction was written first but was not blind ([results/stage4-five-roots.md](results/stage4-five-roots.md)).

```
python -I tests/run_stage4.py
```

## What's next (v0.1)

v0.1 is one small experiment, with no server:

1. Two people on two machines answer the same *absence* question about the RH
   kernel export, and check whether their canonical outputs have the
   **same SHA-256**.
2. A third person checks a *receipt* answer by reading only the lines the
   receipts point to, without scanning the whole export.

If both pass, the core bet holds and the next steps start. If not, the
falsifiers in FRAMEWORK.md §16 say what that means.

## Taking part

Want to be the outsider in a blind round? Read [OUTSIDER.md](OUTSIDER.md).

Open an issue if you:
- know of a system that already does this (falsifier F1: we would rather
  join it than rebuild it);
- have a machine and an afternoon and want to be Runner B in Experiment 1;
- have an independent tool that could answer the same question in a
  different way.

## Credit and AI use

The idea is Timothy Wesley Stone Underwood's. The framework text was drafted
by Claude, an AI model made by Anthropic, in conversation with him, and he
reviewed it. Claude is credited as co-author here and on the commits.
Copyright is held by Timothy, because under current US Copyright Office
guidance an AI can't be an author.

Related work by the same author:
[My-RH-proof](https://github.com/Wesleystone88/My-RH-proof) and its
[export-audit](https://github.com/Wesleystone88/My-RH-proof/tree/main/tools/export-audit)
tool, which is meant to be the first tool on the shelf.

## License

From 2026-11-27 the shelf is licensed under the **Apache License 2.0**
([LICENSE](LICENSE)), the same license Lean and Mathlib use. Anyone may use,
change and share it, including commercially. Anyone who passes it on must
keep the [NOTICE](NOTICE) file, which carries the credit, and must mark the
files they changed.

Versions up to commit `c42bca6` were released under the MIT License, and
those copies stay MIT.

Ideas that are written down but not yet shown are dated in
[ideas/LEDGER.md](ideas/LEDGER.md) by their fingerprint only; see
[ideas/README.md](ideas/README.md).
