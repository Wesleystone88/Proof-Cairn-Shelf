# Codex's third reviews: what reproduced, and what was fixed

2026-12-01. The reviews are Codex's (OpenAI), made by reading the code and running nothing. Claude Code
wrote each control as the review describes it, ran it on the unchanged code, committed the failing test,
then the fix. Each fix is on the branch it belongs to.

**All six items marked MUST on these four branches reproduced, and all six are fixed.** The two further
MUSTs in the document check (`docs.md`) are the README and credit wording, done separately in
`docs-dec1`.

| MUST | Branch | Control | On unchanged code | Fix |
|---|---|---|---|---|
| Intake 1: duplicate manifest rows | `codex-intake` | `tests/check_hostile.py`, control 1: a contradictory copy of the forward-reference row, before the real one | reproduced: the runner stored the last row and passed | a path with two lines is reported with both line numbers and fails |
| Intake 2: a refusal must come from the named record | `codex-intake` | control 2: the cited item repaired, the same unsupported claim put in another item | reproduced: the row for `reported.json` still passed | the files of the case that have accept lines must load; the named file is then added and must be refused |
| Module 1: names that print alike | `module-split` | `tests/check_module_of.py`: `A.«b.c»` against `A.b.c`; a number part against a string of the same digits | reproduced both: rows written, exit 0 | any shared spelling (constants or modules) is listed with its structured parts, nothing is written, exit 1 |
| Clause watch 1: both full forms | `clause-watch-rehearsal` | `tests/check_clause_watch.py` 1, both ways: explicit against implicit binder, over a 2^21-node shared subterm | reproduced: hashes differed, forms were identical, cut short with `...`, no flag | forms are the declaration line with expression hashes, plus a table of every node (binder kind included) |
| Clause watch 2: a collision on one shelf | `clause-watch-rehearsal` | `tests/check_clause_watch.py` 2, both ways | reproduced: the name was not listed | names are collected from both shelves; a name printed by two lines on either is set aside, its lines counted by shelf |
| Footprint: type-only set of an axiom | `footprint` | `tests/check_axiom_footprint.py` 3c: `axiom A : Prop`, `axiom h : A` through the command line | reproduced: `statement(A)` was `{A}` and `statement(h)` `{A, h}` | an axiom's statement set is only what its type reaches |

## Claude Code’s runs of Codex’s proposed controls

1. **Intake:** the original fixtures pass (27 of 27); both mutated copies fail specifically (controls above).
2. **Module lookup on the ladder:** the fixed tool's output is **byte for byte** the committed one: 66,051
   lines, 4,213,913 bytes, SHA-256 `23b03f1d…37eb1`, same as `D:\ladder-export\ladder-modules.tsv`.
3. **Clause watch:** both small cases, both directions, pass. The rerun on the real shelves is in
   [clause-watch-rehearsal-rerun.md](clause-watch-rehearsal-rerun.md): same counts as the original. Codex's
   causal question (repeat the export with first visits reversed) is **open**; not done.
4. **Footprint:** `tests/check_axiom_footprint.py` passes on the Euclid sample and on the ladder (27 of 27
   against Lean's `#print axioms`, all lists empty). The nonempty-theorem comparison with Lean (a SHOULD) was
   not made.
5. **Ancestry:** `git merge-base --is-ancestor 03436f9… 1cfd9bb…` exit **0**; `42c1136… 9d2cc57…` exit **0**.
   This verifies commit order only; the "before the run" timing is as the authors recorded it.
6. **Documents:** the two MUSTs are for `docs-dec1`.

## Published results

- **Footprint:** `results/footprint-rh.md` was not regenerated. From reading the code, only the "statement"
  field of an axiom changes; its numbers and marks do not use it. A note says so, and that the TSV on `D:` has
  the old values on three rows. (A garbled path in that file, from control characters, was repaired.)
- **Module split:** unchanged (byte-identical output).
- **Clause watch:** the original result is unchanged; the rerun is its own file.

## Not acted on (SHOULD and NOTE)

| Review | Kind | In one line |
|---|---|---|
| intake | SHOULD | an unrecognised outcome (such as "outcome pending") should be an error, and link targets checked too |
| intake | NOTE | record migration, and builder comparison, are as the manifest says |
| intake | NOTE | the branch has no pre-registration, so no verdict to score |
| module | SHOULD | validate both TSV fields (a tab in a module string gives a third field) |
| module | NOTE | the counts (66,051 / 59,490 / 58,031 / 6,561) say nothing about the 31 hand-written declarations |
| module | NOTE | the RH handoff in `STONES.md`: intersect with all constants of a line, check uniqueness |
| module | NOTE | no pre-registration; the ladder numbers are descriptive |
| clause watch | NOTE | the registered verdict is NOT HELD; the binder-blind match is a later observation |
| clause watch | NOTE | the evidence fits first-encounter merging; it does not show visit order caused each difference |
| clause watch | SHOULD | isolate first encounter in a controlled export, with the visit sequence recorded (**open**) |
| footprint | SHOULD | report a referenced name that has no defining declaration (an incomplete footprint) |
| footprint | SHOULD | compare a nonempty theorem against Lean's own answer |
| footprint | NOTE | both registered expectations read HELD; the ordering rests on the recorded metadata |
| footprint | NOTE | what the measurements count (declaration lines, whole inductive blocks, direct mentions) |

## What is not in the suite

`tests/check_module_of.py` (needs Lean 4.33.1) and `tests/check_clause_watch.py` are new files that
`tests/run_suite.py` does not list yet. The hostile and footprint controls are in files the suite already runs.
