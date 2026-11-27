# Proof-Cairn-Shelf, stage 3: the shelf at full size

| | |
|---|---|
| Date | 2026-11-26 (night) to 2026-11-27 |
| Written by | Claude (Anthropic; Claude Opus 5.5), working overnight at Timothy Wesley Stone Underwood's request |
| Goal set by Timothy | "Tomorrow we should have something ready for a more serious test." |
| Status | Built and tested on synthetic exports. **The real-export run in §4 has not been run yet.** §4 and `questions/stage3-rh.json` were written before it, and must not be edited after it. |

## 1. What "the main goal" means here

Stages 1 and 2 proved the ideas on toy files: fingerprints, receipts, absence answers,
controls, breadcrumb trails. The real target is the RH kernel export:
- 61.5 GB unpacked, 1,080,769,508 lines and 1,468,418 declarations;
- too big to copy around, and too big to read twice casually.

So the serious test is the shelf doing its whole job **on the real file**:
1. Hold the export as fingerprinted pages, tied to Andrew Sutherland's published SHA-256.
2. Answer many questions about it in **one** pass, with memory that doesn't grow with the
   file.
3. Back every "it is HERE" answer with a breadcrumb receipt that a checker verifies by
   reading only those lines.
4. Check every answer against a **different tool's** answer that was published before
   this run.
5. Set up a **blind round**: fresh questions whose answers nobody has published. Our side
   commits to its answers first, and an outsider with another tool answers without seeing
   ours. That is the replication rule Timothy set on 26 Nov: a different tool **and** an
   outsider (FRAMEWORK.md, Addendum 2).

## 2. What was built (all new files; stage-1 and stage-2 code is unchanged)

| Piece | What it does |
|---|---|
| `tools/shelf_stream.py` | **Packed store**: objects kept zlib-compressed on disk but still named and checked by the SHA-256 of their uncompressed bytes. **Ingest**: one pass from a `.zst` (or plain) export into pages, page table, whole-payload SHA-256 and line count. **run_batch**: many questions, one tool, one pass; each question still gets its own run record. **Salted commitments** for blind replication. |
| `tools/lean_stream.py` | The streaming tool. It reads pages straight from the store, checking each one, and answers `survey`, `duplicate_ids`, `field_openings` (with breadcrumb receipts, including structures and recursor rules), `field_unopened` and `struct_fields` in one pass. Memory grows with the number of *marked* expressions, not the file. |
| `tools/path_check.py` | The receipt checker for any size of payload. It reads only the receipt's lines and re-derives every link: the declaration root, the expression chain, the accessor's name-to-index binding, and the names. |
| `tools/alt/idcheck.awk` | A second tool for "no id twice", written in awk, sharing no code. On a clean export it prints exactly the same bytes as `lean_stream.py`. |
| `tools/adapters/export_audit_result.py` | Turns export-audit's output into the same canonical answer shape, so a different tool can be compared byte for byte. |
| `tools/serious_test.py` | Runs §4 end to end: preflight, ingest, the published-hash check, one pass, comparisons, receipt checks, forgeries on real receipts, a report, and the blind-round spec. A second mode runs our side of a blind round and publishes only commitments. |
| `fixtures/stage3/make_synth.py` | Builds synthetic exports in the real format, with known answers worked out by independent bookkeeping. |
| `questions/stage3-rh.json` | The real-export questions **and their expected answers**, written before the run (§4). |

### The one rule that has to match export-audit exactly

**What counts as "own".** export-audit treats every declaration inside *any* structure
audited in the same run as that structure's own, and doesn't report it. So the answer to
"who opens DivT.geo?" depends on which other structures were audited alongside it.
- `lean_stream.py` makes this an explicit question parameter, `own_structs`. The default
  is just the question's own structure.
- The comparison in §4 passes the exact list from the 26 Nov run: DivT,
  LinkedFamilyData, TiedDataSAlt.
- Test F2 shows the difference on purpose: a helper inside one structure's namespace that
  opens another structure's field appears under one rule and not under the other.

**What counts as statement vs proof for a structure.** For an `inductive` block, the
statement roots are every type, constructor and recursor type, and the proof roots are
the recursor rules. The block is named after its first type. This is export-audit's
definition, mirrored exactly.

## 3. Engineering tests on synthetic exports (F1–F13)

These were written while building, and some development runs came before they were
frozen. They test the machinery against known answers. They are **not** the scientific
pre-registration; §4 is. Results: `results/stage3-results.md`.

| ID | What it checks |
|---|---|
| F1 | All 12 target fields equal the generator's truth, including fields with no accessor, structures, recursor rules, deep chains, shared expressions and numeric and non-ASCII names. Every receipt passes. Counts and duplicate check are correct. |
| F2 | The own rule, both ways. |
| F3 | The same answers as stage 2's `lean_ops.py` on its fixtures (a different implementation). |
| F4 | The same openings as export-audit on the synthetic export. **Finding:** export-audit's base name printer writes numeric name parts as `#` (by design in its `fullname`). The 26 Nov wrapper (`scan_export.py`) already prints them correctly, and its output is what §4 compares against. Once that is accounted for, the two tools agree on every opening. |
| F5 | Forged receipts are rejected: a renamed declaration, a dropped crumb, a crumb pointing elsewhere, the wrong root inside a structure, statement and proof swapped, a receipt moved to another field, and an unnamed field relabelled. |
| F6 | Ingest is reproducible: the same bytes and page size give the same page table, packed or plain, from `.zst` or plain input. |
| F7 | A damaged page is caught, and the run is recorded as interrupted, with no answer. |
| F8 | "No id twice" with two tools: on a clean file the awk output is byte-identical, and on a forged file both catch the duplicate. |
| F9 | Salted commitments verify only with their own salt and value, and hashing every possible small answer does not reveal them. |
| F10 | One pass answers a whole batch, with one run record each, a shared batch id, controls evaluated, and the status view working on a packed store. |
| F11 | `struct_fields` recovers field names and indices from the accessors. |
| F12 | An untrusted tool is refused. |
| F13 | A full rehearsal of `serious_test.py` on a synthetic stand-in, including the blind pass. |

**Speed and size, measured here** on 3.09 million synthetic lines (2-core cloud
workspace, Python 3.13):
- scanning ran at about 368,000 lines/s, which projects to about **49 minutes** for
  1,080,769,508 lines;
- ingest ran at about 150 MB/s, so about **7 minutes** for 61.5 GB, plus `.zst`
  decompression;
- pages compressed about 5×, so roughly **12–15 GB** for the real export (exFAT's 1 MB
  clusters included);
- the awk check ran at about 2.3 million lines/s.

The earlier full-export scans took 153 minutes, mostly spent waiting on the Windows pipe;
reading local pages avoids that pipe.

## 4. Pre-registration: the real RH export (written before the run)

**Input.** `solution.ndjson.zst` from <https://math.mit.edu/~drew/grh/>:
- compressed: 7,699,933,588 bytes, SHA-256 `61a8938ad5f5e57397c1c0e3b954916af546d9004ade01c3555744a681b05381`;
- uncompressed SHA-256 `5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e`.

Both hashes come from earlier verified runs, recorded in My-RH-proof `notes/`.

**Stop rule.** If the ingested bytes' SHA-256 is not the published one, nothing else runs
(serious_test.py exits with code 2).

**The questions** (`questions/stage3-rh.json`, 39 questions, one pass):

| # | Question | Expected answer (written now) | Where the expectation comes from |
|---|---|---|---|
| 0 | `survey` | 1,080,769,508 lines; 1,468,418 declarations: 1,246,110 thm, 214,241 def, 7,969 inductive, 91 opaque, 3 axiom, 4 quot | two earlier scans of the same file (25 and 26 Nov) |
| 1 | `duplicate_ids` | `{"duplicate_count":0,"duplicates":[],"monotonic":{"ie":true,"il":true,"in":true}}` | lean4export writes children before parents; **never checked for the whole file before**. If ids turn out not to increase but there are still no duplicates, receipts stay valid and the expectation about ordering simply failed. |
| 2–31 | `field_openings` for all 30 fields of `Formalism.L2.TiedDataSAlt` (25) and `GlobalTheory.Mem.Top.Bl.DivT` (5), with `own_structs` = DivT, LinkedFamilyData, TiedDataSAlt | **byte-identical** to export-audit's answers from 26 Nov (the value SHA-256 for each field is in the spec) | export-audit v2 through `scan_export.py`, My-RH-proof commit 6050213, `results/export-names/scan.json` (sha256 `53ab0214…`). A different tool, run earlier. |
| 32–33 | `field_openings` for `GlobalTheory.Mem.Top.Bl.OAt` `geo` (0) and `lam` (1), own = OAt | the declarations named must be exactly geo: `divEx_geoCl`, `oAt_setDiv`; lam: those two plus `T.parameter_of_discrete_series_ray_alt`. Expected split: all in proofs. | the 25 Nov scanner (a third tool), which didn't split statement from proof; the split comes from reading the source |
| 34–38 | `struct_fields` for SpectralDataCompatible, JointsSAlt, HostDatumWithTies, BundleWitness, Pin | recorded only | they set up the blind round (§5) |

**Controls** on every field question:
- positive: `DivT.loc` must be opened in exactly `GlobalTheory.Mem.Top.Bl.WitTr.divT_setDiv`;
- negative: `TiedDataSAlt` field `#1` must be opened nowhere.

**Also pre-registered:**
- **R1:** every breadcrumb receipt for questions 2–33 passes `path_check.py`, reading only
  a small fraction of the 15,000 or so pages;
- **R2:** both forgeries built from a real receipt are rejected;
- **R3** (optional): the awk check over the `.zst` prints bytes identical to question 1's
  answer.

**What the outcomes would mean:**
- **All match.** Two independently written tools agree exactly on every opening of 30
  fields of the real proof, every claim has a receipt anyone can check cheaply, and the
  file is shown to have no duplicate ids, which is what the receipts rest on. That is the
  first real cross-tool result for the shelf.
- **A field answer differs from export-audit's.** That is a DISPUTED answer, not a
  failure to hide. The receipts show exactly which declarations one tool sees and the
  other doesn't, so the difference can be settled by reading those lines. Both answers
  stay on the shelf.
- **A receipt fails its check.** Either the tool or the checker has a bug. The answer
  stays SINGLE-RUN until it is fixed and re-run.
- **There is a duplicate id.** Receipts on this export can't be trusted until it is
  understood. That would be a real finding about the export itself.

## 5. The blind round (after §4)

The answers in §4 are not blind, because export-audit's answers are already public. For a
real test of Timothy's rule (a different tool **and** an outsider), the questions must
have answers nobody has published:
1. The `struct_fields` answers in §4 name the fields of five structures.
   `serious_test.py` turns them into `…-blind-round.json`: field-opening questions for
   every named field.
2. **Our side** (pass 2) answers them and publishes only salted commitments to each
   answer's value hash. The salts stay private, outside the repository.
3. **An outsider**, using a tool other than `lean_stream.py`, answers the same questions,
   writes each answer in the canonical form (OUTSIDER.md), and publishes their own salted
   commitments *before* seeing ours.
4. Both sides reveal. Where the value hashes match, a different tool and a different
   person got the same answer without seeing each other's, and that answer is REPLICATED.

## 6. Honest limits

- **The tool reads the store directly.** For a 61 GB input, the tool reads the declared
  page table's pages from the store instead of getting a private copy. An honest tool
  reads only what it was given. A malicious one could read other objects, so tools must
  still be trusted before they are run (F12).
- **Memory on the real export is a projection.** It depends on how many expressions
  contain a target field. The synthetic stress test peaked around 0.5–1.2 GB with very
  heavy sharing. The real export has fewer field users but many more names.
- **The OAt comparison is weaker than the others.** It is against the 25 Nov scanner,
  which listed declarations without the proof/statement split.
- **The receipts rest on the "no id twice" check.** That is question 1, and the awk run
  can back it up with a second tool.
- **A different tool doesn't mean a different person.** §4 is a different tool. The
  different person comes in §5.

## 7. How to run it

```
pip install zstandard          # or put zstd on PATH
python -I tests/run_stage3.py  # engineering tests (F1-F13)
python -I tools/serious_test.py --store D:/rh-shelf --source D:/rh-data/solution.ndjson.zst \
    --spec questions/stage3-rh.json --contributor timmy --machine timmy-pc-windows \
    --out results/stage3-rh
```

MORNING.md has the exact paste.
