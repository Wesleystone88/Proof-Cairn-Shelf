# Proof-Cairn-Shelf, stage 4 (plan): read once, answer fast, then cut

| | |
|---|---|
| Date | 2026-11-27 (afternoon), written after stage 3b came back |
| Written by | Claude (Anthropic; Claude Opus 5.5), at Timothy Wesley Stone Underwood's request (*"Speed is our next challenge"*) |
| Status | **A plan. Nothing in it has been built yet.** Before anything here runs on the real export, the exact expectations get written down first, the same way as in STAGE3.md §4 and STAGE3B.md §5. |

## 1. Why: what one pass costs today

Every question re-reads all 1,080,769,508 lines as text. These timings come from Timothy's
PC (Windows 10, Python 3.10):

| Run | What | Time |
|---|---|---|
| stage 3 | ingest: 61.5 GB into 14,680 checked pages | 13.5 min |
| stage 3 | `lean_stream.py`: 39 questions in one pass | 48.5 min |
| stage 3b | `order_check.py`: 2 questions in one pass | **59 min** (3,541 s) |
| stage 3b | `ordercheck.awk` (Git for Windows' awk), fed the same pages through a pipe | **2 h 24 min** (8,621 s) |

Decompressing the pages and checking their fingerprints takes a few minutes. Almost all the
rest is **parsing text, line by line, every time**.

## 2. What stage 3b made possible

Stage 3b showed, with two tools that share no method, that the real export is in perfect
order (`results/stage3b-order.md`):
- **Ids count up by one with no gaps:** 1,065,214,335 expressions numbered from 0, 14,065,150
  names and 21,604 levels numbered from 1.
- **Nothing is used before it's defined.** That covers 2,131,242,100 expression references,
  93,190,960 name references and 2,301,801 level references, with 0 forward references and
  no unknown keys.

That has three consequences:
1. **An id can be a position in a table.** Expression 12,345 is simply row 12,345, with no
   lookups or hashing needed.
2. **The file can be split across parallel belts.** Each piece of the file defines a known,
   unbroken range of ids, so pieces can be read at the same time and their results put
   straight into place. There is no stitching step.
3. **Cutting is one backward sweep** (FRAMEWORK.md, Addendum 3). Walking from the end towards
   the start finds everything the headline theorem needs.

## 3. The index: read the phone book once

Parse the pages **once** into a compact table of numbers, then answer questions from the
table instead of the text.

- **One row per expression:** its kind (app, lam, forallE, const, proj, …), its children's
  ids and one extra number (a constant's name id, or a projection's structure and index).
  Expressions with more than two children, such as `letE`, keep the extra ones in a small
  side table.
- **One row per name** (parent and part) and **one per level**.
- **One row per declaration:** its kind, name, statement root, proof root, and extra roots for
  inductive blocks.
- **Fixed, documented byte layout,** so the same export always gives byte-identical index
  files. That's what lets a second builder check the first.
- **Rough size** (to be measured): about 13 bytes per expression, so on the order of 10–15 GB.
  It is stored on the shelf as ordinary fingerprinted pages, **derived from** the export's
  page table by a named builder.

**The index is trusted the shelf's way.** Two builders written independently, one in Python
as the reference and one in a compiled language (Rust or C), each build it from the same
pages. If their fingerprints match, the index is REPLICATED, and everyone can reuse it
without re-reading the text. The compiled builder is also where the big speedup comes from,
and it's a natural piece for an outside contributor to bring.

**Parallel belts.** The builders split the pages across all the CPU cores. Each line belongs
to the page it starts on, so every belt knows exactly which ids it is writing.

## 4. Answering from the index

**Regression first.** The 32 stage-3 field answers are re-answered from the index, and must
be **byte-identical** to `results/stage3-rh.json`. Those answers are already cross-checked
against export-audit, so this tests the index against two tools at once, without paying for
another slow pass.

**Then the reductor's first measurement:**
- Of the 1,468,418 declarations, how many are reachable from `riemannHypothesis`?
- How many expressions do they use?
- What does the cut export (a new payload derived from the original) look like?

## 5. Goals (to be fixed as numbers before the real run)

- Building the index once costs no more than one stage-3 pass. After that, a field-openings
  question, or the whole stage-3 batch, takes **minutes, not an hour**.
- Both builders produce byte-identical indexes on the synthetic exports, on lean4export's
  example, on the Euclid and Lean-core exports, and then on the real export.
- The regression in §4 is byte-identical.

## 6. Honest limits

- **The index is derived data.** Its trust comes only from the two builders agreeing and
  from the regression. Until then it is SINGLE-RUN like anything else.
- **The export knows names, not files.** It records `Nat.add_comm` but not which module that
  came from. So "the project's own pieces versus Mathlib" can't be read off the export alone.
  Name prefixes get it wrong (meta-codex hit exactly this with `Nat.add_comm`). The split
  needs module information from a Lean build, and that is a later step.
- **Disk space.** Another 10–15 GB on D:, next to the 15 GB of pages.
- **Ingest stays as it is.** The pages remain the source of truth, and the index can always
  be rebuilt from them.

## 7. Order of work

1. Write the index's exact byte layout (spec) first.
2. Build the Python reference builder, with tests: synthetic exports, lean4export's example, the
   Euclid and Lean-core exports.
3. Build the compiled builder. The two must produce byte-identical indexes on every test
   input.
4. Write down the real-export expectations, then build the index on the real export with
   both builders and compare fingerprints.
5. Run the §4 regression against stage 3.
6. Run the reductor's first measurement.

This comes after blind round 1. Our commitments (45 of them) were published on 27 November
in `results/blind-round-1.json`.
