# Proof-Cairn-Shelf, stage 3b: id order, and defined before use

| | |
|---|---|
| Date | 2026-11-27 (morning) |
| Written by | Claude (Anthropic; Claude Opus 5.5), at Timothy Wesley Stone Underwood's request |
| Status | Built and tested on synthetic exports and on lean4export's own example output. **The real-export run in §5 has not been run yet.** §5 and `questions/stage3b-order.json` were written before it, and must not be edited after it. |

## 1. What happened in stage 3

The first run on the real RH export (`results/stage3-rh.md`, commit 6a5978b) gave these
results:
- the export's hash matched the published one;
- all 32 field answers matched;
- every breadcrumb receipt checked out;
- both forged receipts were rejected.

One expectation failed. Question 1, `duplicate_ids`, found **no id defined twice**, but it
reported that expression ids are **not** in increasing order (`"ie": false`). The prediction
was that they would be. STAGE3.md §4 had said in advance what that outcome means: the
receipts stay valid, and only the prediction about order failed. Those results stay exactly
as they are, and nothing in them has been edited.

## 2. The likely cause: my checker, not the file

lean4export numbers **expressions from 0**, but names and levels from 1, because name 0
(the empty name) and level 0 (zero) are built into the format.
- In its source (`Export.lean`, `getIdx`), a new id is the size of the id table at that
  moment. The expression table starts empty, so its first id is 0. The name and level
  tables start holding one entry each, so their first ids are 1.
- lean4export's own example export (`examples/Nat.add_succ.ndjson`, now in
  `fixtures/lean4export-example/`) has `{"ie":0,"sort":1}` as its first expression line.

`lean_stream.py` and `idcheck.awk` started from "largest id so far = 0". So expression 0, the
very first one, already looked out of order. The synthetic test exports number expressions
from 1, so no test caught it. On lean4export's own example file, the old awk checker prints
`not increasing: ie 0 after` (nothing) and reports `"ie": false`, which is the same failure
as on the real export.

**The fix** is one line in each tool: start from −1, so the first id of each kind is never
called out of order. Test G1 runs the fixed tools on an export numbered from 0, like
lean4export's.

This explains the result, but it is **not yet proof**: something else in the real file
could also be out of order. That's what §5 checks.

## 3. Why check "defined before use"

The streaming tools read the 61 GB file **once**, front to back. That only works if every
line comes after the lines it is built from, the way a recipe comes after its ingredients.
If an expression used a child that appeared later in the file, the tool would already have
moved past the point where it could notice the field being opened, and it would miss it
without any warning.

lean4export's source writes every part before the thing made from it, so it should hold.
The stage-3 field answers also matched export-audit, which reads the whole file before
answering. That is evidence for those 32 fields only. The blind round asks about fields
**nobody has checked**, so the assumption is checked across the whole file first.

## 4. What was built

| Piece | What it does |
|---|---|
| `tools/order_check.py` | One pass over the stored pages, each page checked against its fingerprint. **`id_order`**: for each kind of id, how many there are, the first and last, how many are out of order, whether each is exactly one more than the one before ("dense"), and the first 20 out-of-order places. **`defined_before_use`**: every reference a line makes must point to an id defined on an earlier line. That means an expression's children, names and levels; a name's prefix; a level's parts; and a declaration's names, statement and proof roots. It keeps a table of every id defined so far. It reports references checked, forward references, the first 20 of them, and any integer key it doesn't know (`unknown_keys`; this must be empty for the check to be complete). It shares no code with `lean_stream.py`. |
| `tools/alt/ordercheck.awk` | The second tool, with a **different method**: it keeps no table, only the largest id of each kind so far. If every id is exactly one more than the last, starting where the format starts, then "defined before use" means "no larger than the largest so far". If that ever fails, this method can't decide, and it prints `"unknown"` rather than guess. On the same input it prints byte-identical answers to `order_check.py`. |
| `tools/order_test.py` | Runs §5 with one command. It reuses the pages stage 3 stored on D:, stops unless they are the published export, and runs both tools side by side (the awk tool reads the same checked pages through a pipe). It then compares everything with the spec and writes the report. |
| `questions/stage3b-order.json` | The two questions and their expected answers, written before the run. |
| fixes | `lean_stream.py` and `tools/alt/idcheck.awk` start from −1 (§2). `make_synth.py` can number expressions from 0 (`first_ie=0`). |

Both tools skip one thing: an expression's free-form `mdata` "data" object can hold any key
at all, so it isn't read as references. An empty list holds no ids.

### Engineering tests (G1–G7)

The results are in `results/stage3b-results.md`.

| ID | What it checks |
|---|---|
| G1 | An export numbered from 0, like lean4export's: the fixed `lean_stream.py` reports ids in order with no duplicates, the fixed `idcheck.awk` prints the same bytes, and all 12 field answers still equal the truth. |
| G2 | A clean export: ids dense and in order, nothing forward, no unknown key, and the count of references checked equals a third count made by parsing every line as JSON. The awk tool's output is byte-identical on both answers. |
| G3 | Three forged references to later ids (an expression's child, a name's prefix and a theorem's proof root), with ids still in order. Both tools report exactly those three, on the same lines. |
| G4 | A parent moved above its child. `order_check.py` reports the forward reference and the out-of-order id. The awk tool agrees on the order and says "unknown" for defined-before-use, as its method requires. |
| G5 | An `mdata` "data" object with keys named like references is skipped, and an integer key neither tool knows is reported by both. |
| G6 | **Real lean4export output** (its own example file): expressions numbered from 0, everything dense, in order and defined before use. Both tools agree. |
| G7 | `order_test.py` end to end on a synthetic stand-in. With the wrong export hash it stops before answering anything. |

**Speed**, measured on 3.1 million synthetic lines in the cloud workspace:
- `order_check.py`: about 610,000 lines/s, so **about 30 minutes** for the real export;
- mawk: about 600,000 lines/s;
- gawk (what Git for Windows ships): about 290,000 lines/s, so **about an hour**.

The two tools run side by side, so the whole run takes about as long as the awk tool does.

## 5. Pre-registration: the real RH export (written before the run)

**Input.** These are the pages stage 3 stored:
- page table `c2ce6c33c2abe02ac83304ba1603c2eb175d445b6f4c1a170266c444a7dc6f36`;
- payload SHA-256 `5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e`, which is
  the published one.

**Stop rule.** If the stored export isn't the published one, nothing runs (exit 2).

**Expected answers** (exact, except values marked *recorded*):

| Question | Expected | Why |
|---|---|---|
| `id_order` | expressions: first **0**; names: first **1**; levels: first **1**. For all three: **dense, 0 out of order, no examples.** Counts and last ids are *recorded*. | lean4export's `getIdx` (§2) |
| `defined_before_use` | **0 forward references** of every kind, no examples, **no unknown keys**. References checked are *recorded*. | lean4export writes parts first (§3) |
| awk, both answers | **byte-identical** to `order_check.py` | a second tool with a different method |

**Derived checks, also written now:**
- **D1.** The lines that define an id must add up to
  1,080,769,508 − 1 (meta line) − 1,468,418 (declarations) = **1,079,301,089**. Both
  counts come from the stage-3 survey, which matched.
- **D2.** For each kind: dense means last = first + count − 1.

**What the outcomes would mean:**
- **All hold.** The stage-3 "out of order" was my checker's starting value, not the file.
  Every id in the real export is defined once, in order, and before anything uses it. That
  is the assumption every streaming answer and every receipt rests on, now checked by two
  tools that don't share a method. The blind round can go ahead.
- **Expressions start at 0 but something else is out of order.** The examples name the
  exact lines. Stage 3's question-1 result stands as a real finding about the file, and I
  look at those lines before the blind round.
- **A forward reference.** The streaming tools could miss openings near those lines. The
  32 stage-3 answers still stand, because they were checked against export-audit, which
  doesn't stream. But no new streaming answers until it's understood.
- **An unknown key.** The check is incomplete for that key. The key gets classified, and
  the check runs again.
- **awk differs.** One of the two tools has a bug. The answer stays SINGLE-RUN until it's
  found.

## 6. Honest limits

- **Same author.** Both tools were written by the same author (Claude), on the same night.
  They differ in language and method, but they aren't independent people. The outsider in
  the blind round is.
- **The awk method has a precondition.** It decides defined-before-use only while ids are
  dense and in order. If they aren't, it says "unknown", and `order_check.py`'s answer
  stands alone.
- **This checks the wiring, not the maths.** It checks that references point backwards. It
  doesn't check that the expressions mean what Lean says they mean. Lean's kernel and
  external checkers such as nanoda and lean4checker do that.
- **Source version.** The lean4export source read in §2 is a later commit (format 3.1.0)
  than the example file (format 3.0.0). The id numbering is the same in both, and the run
  checks it on the real file anyway.

## 7. How to run

```
python -I tests/run_stage3b.py          # engineering tests G1-G7
python -I tools/order_test.py --store D:/rh-shelf --spec questions/stage3b-order.json \
    --contributor timmy --machine timmy-pc-windows --out results/stage3b-order
```
