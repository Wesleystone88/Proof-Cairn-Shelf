# Cross-machine run: S2 absence question

**Date:** 2026-11-26
**Command on each machine:** `python -I tools/shelf.py --store <scratch> demo-s2 --contributor claude --machine <label>`
**Label:** CROSS-MACHINE, SAME OPERATOR. This is **not** REPLICATED: one operator (Claude) ran both, so
nothing about independent people is shown. It tests whether the *bytes* come out the same on
different machines and software.

| | Machine A | Machine B |
|---|---|---|
| Label | `cloud-workspace` | `timmy-pc-vm` |
| Where | Anthropic cloud workspace | Linux VM on Timothy's PC |
| OS | Linux 6.18.44 | Linux 6.8.0-149 |
| Python | 3.13.18 | 3.10.12 |
| Tool (`shelf_ops.py`) sha256 | `e105bcc7…4775` | `e105bcc7…4775` |
| Fixture page table sha256 | `a9faa4c3…30d4` | `a9faa4c3…30d4` |
| Question sha256 | `e803535c…651c` | `e803535c…651c` |
| Controls | both passed | both passed |
| **Answer sha256** | **`3fe4b765…245c`** | **`3fe4b765…245c`** |
| Run record sha256 | `4b2d3961…c4c7` | `5711a1a3…4b4f` |

**Result: MATCH.** Same question, same canonical answer bytes:

```
{"kind":"answer","question":"e803535cd5cddcd6831842d4b0e78f5eab7648f5d93ad7518b9bb1ca6d21651c","receipts":[],"result":"absent","schema":1}
```

The run records differ, as they should: each run is its own occurrence with its own ID,
machine and date.

Both machines also ran the full test suite: 24 of 24 passed on each
(`mvp-results.md`, `mvp-results-pc.md`).

## Still to do

- **Native Windows.** Both runs above are Linux. A run with Windows Python is the real test of
  line endings and text encoding (falsifier F2's most likely cause). `.gitattributes` keeps
  file bytes exact on checkout, and the tool writes only bytes, so the answer is expected to
  match. That expectation is written here before the run.
- **A second person.** Real replication needs someone else, on their own machine, from a fresh
  clone (FRAMEWORK.md §14, Experiment 1).
