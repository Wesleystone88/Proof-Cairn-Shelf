# Proof-Cairn-Shelf, stage 2: path receipts on a Lean export

| | |
|---|---|
| Date | 2026-11-26 |
| Written by | Claude (Anthropic; Claude Opus 5.5), at Timothy Wesley Stone Underwood's request |
| Status | Pre-registered **before** the stage-2 tool was written or run. Results go in `results/stage2-results.md`; this section is not edited after the runs. |

## The idea in one picture

A claim like "declaration X opens field a" is a **receipt claim**: it says *where*. In a Lean
kernel export, the "where" is not one line. The declaration's line points at an expression,
which points at another, and so on down to the spot that takes the field out of the structure.

So the receipt is a **breadcrumb trail**: the short list of export lines leading from the
declaration down to that spot, plus the lines that spell out the names involved. A checker
fetches just those lines (by byte position, from their pages) and checks that each crumb
really points to the next. It never reads the rest of the export.

*Standard terms:* a witness path in the term DAG; certificate checking by local verification.

On the real RH export (about 1.08 billion lines), a trail is expected to be tens to hundreds
of lines. The cost depends on how deep the term is, not on how big the file is.

## What the checker assumes

Each id in an export (`"ie"` for expressions, `"in"` for names) is defined on exactly one
line. That is part of the lean4export format, and a checker reading one line can't confirm
it, because it is a claim about the *whole file*: an **absence** claim ("no id is defined
twice"). On a real export it would be checked once, by full scans that two runs agree on, and then
every receipt check could rest on it. In stage 2 it is stated as an assumption, and the tests
include a forged duplicate line to show what the assumption protects against.

## Pieces

- `fixtures/stage2/fixture.ndjson` and `fixture_use_c.ndjson`: copied unchanged from
  export-audit (`My-RH-proof/tools/export-audit/tests/`, commit 8065b8a). They are hand-built
  exports in lean4export format 3.1.0, with a structure `T.S` whose fields are `a`, `b`, `c` and `d`.
  - sha256 `983ea042…1593` (fixture.ndjson, 7,260 bytes, 120 lines)
  - sha256 `21a814b5…040f` (fixture_use_c.ndjson, 7,545 bytes, 126 lines)
- `tools/lean_ops.py`: a new tool with the same command-line contract as `shelf_ops.py`. Its
  operations are `field_openings` (receipt answer), `field_unopened` (absence answer) and
  `duplicate_ids` (absence answer about the whole file; see E7).
- `tools/lean_checks.py`: the path-receipt checker.
- `tools/shelf.py` and `tools/shelf_ops.py` are **not changed**, so every stage-1 fingerprint
  stays valid.

Rule used by both operations: a declaration **opens** field F of structure S if its
proof (`value`), or for "statement only" its `type`, reaches either a `proj` node on S at
F's index or a `const` naming S's accessor for F. Declarations inside S's own namespace
(the accessor, `casesOn`) don't count.

## Pre-registered expectations

**E1. Receipt question, field `a`, fixture.ndjson.**
- **Expected answer:** opened in proof by `T.projA` (a raw projection) and `T.useA` (through the
  accessor `T.S.a`); statement only: none.
- **Controls:** field `d` must give `T.wrapD`, with its receipt starting at byte 5928 (line 98).
  Field `c` must give nothing.
- **Check:** every receipt must pass the path checker, and the checker must read fewer lines
  than the file has.

**E2. Forged receipts are rejected.** Each of these must fail the check:
- (i) changing the declaration name the receipt claims;
- (ii) dropping one crumb from the middle of a trail;
- (iii) pointing one crumb at a different line;
- (iv) claiming "in the proof" for a trail that starts from the statement;
- (v) a trail that ends at a projection of the wrong field index.

**E3. Absence question, field `c`, fixture.ndjson.**
- **Expected answer:** `UNOPENED`.
- **Controls:** field `a` must give `OPENED`. Field `b`, which is only mentioned in a statement,
  must give `UNOPENED`, because statement mentions are not proof openings.
- **Repeat:** two runs must give byte-identical answers (MATCH, not REPLICATED).

**E4. Same question, other export.** Field `c` on fixture_use_c.ndjson must give `OPENED`, with
a receipt for `T.useC` that passes the checker.

**E5. Agreement with an independent tool.** On fixture.ndjson the new tool's labels must match
export-audit's:
- a: opened in proof by `T.projA` and `T.useA`;
- b: statement only, `T.mentionB`;
- c: none;
- d: `T.wrapD`.

export-audit v2 (sha256 `d6a3d21b…11e8`) was run on fixture.ndjson before this file was
written, and gave exactly those labels. The new tool shares no code with it.

**E6. A duplicate-id forgery.** Append a second line defining an existing expression id, and
build a receipt that uses it. The path checker **accepts** it, because a checker that sees only
the trail cannot see the duplicate. That is why the "no id twice" absence claim has to be
checked separately. This is an expected, recorded limitation, not a pass.

**E7. The "no id twice" check.** A third operation, `duplicate_ids`, scans the whole export and
answers with the ids defined more than once, or `[]`.
- **Expected:** `[]` on both clean fixtures, and expression id 36 on the E6 forgery.
- **What it shows:** this is the absence claim the path checker rests on. It catches what the
  path checker cannot.

(E7 was added after E1–E6 were written, but before anything was run.)

## Not in stage 2

- Running on the real 61 GB export. The tool loads the whole file into memory, which is fine for
  fixtures; the real export needs a streaming version.
- A second person.
