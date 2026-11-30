# Proof Microscope v0.1: inventory (Phase A)

2026-11-30, by Claude (Claude Code), after reading the repository. Written before anything was
built. The spec is [SPEC.md](SPEC.md); its Addendum 1 wins where they differ.

## Exists and will be reused

| What | Where | Used for |
|---|---|---|
| Lean's own record of the Odd Ladder: statements, 106 moves, goals, kernel terms, axiom lists, rungs | [../ladder/ladder-data.json](../ladder/ladder-data.json) | Levels 1 and 4 |
| The ladder step-through page | [../ladder/ladder-viewer.html](../ladder/ladder-viewer.html) | look and wording |
| Ladder export and its `pcs-index/1` index (outside the repository: 348 MB) | `D:\ladder-export`; [../ladder/EXPORT.txt](../ladder/EXPORT.txt) | every edge, node and receipt |
| Index reader: rows, names, declaration lines, byte offsets, fingerprints | [../../tools/index_read.py](../../tools/index_read.py) | Level 5 |
| Reachability and shortest routes | [../../tools/path_find.py](../../tools/path_find.py) | Level 3 |
| "via statement" / "via proof", helper folding | [../../tools/path_find_readable.py](../../tools/path_find_readable.py) | Level 3, test 7 |
| Definitions behind a statement | [../../tools/reading_list.py](../../tools/reading_list.py) | marking the reading list |
| Dominator regions | [../../tools/spine.py](../../tools/spine.py) (from the `spine` branch) | Level 2 |
| Answer key for the ladder's routes | [../../questions/pathfinder-ladder.json](../../questions/pathfinder-ladder.json), [../../results/pathfinder-ladder.md](../../results/pathfinder-ladder.md) | test 2 |

## Missing

- **No receipts for dependency edges.** The shelf's receipt checkers
  (`tools/shelf_ops.py`, `tools/lean_ops.py`) answer other questions (exact lines, field
  openings). An edge's evidence here is the user's declaration line and its fingerprint.
- **No shelf pages for the ladder export,** so no page fingerprints.
- **No per-declaration check result** beyond Lean accepting `Ladder.lean`. Lean's core
  declarations have no check recorded here.
- **No Lean text for core declarations:** only their expressions.
- **No checked translations.** Notation exists only as the ladder's docstrings.
- **No Boundary Mapper.** `samples/proof-engine/` is an idea with a small prototype, not a tool.

## Will be added, all inside `samples/proof-microscope/`

- `build_data.py`: calls the tools above and writes the page's data; deterministic.
- `index.html`, `microscope.css`, `microscope.js`: static, no framework, no network.
  **Codex is writing these now** (`codex-lane/microscope-ui`, task C2), with the data contract
  they read. `build_data.py` will produce that contract; if Codex's work is not there, Claude
  Code writes the page.
- `tests/test_microscope.py`: acceptance tests 1 to 4, 6 to 12 and 14, and the region check.
- `REPORT.md`, `README.md`, screenshots.

Nothing outside this folder changes, and no existing tool is copied or rewritten.

## Facts to recalculate, not assume (spec §5, Addendum 1 item 5)

Theorems, proof moves, Ladder theorems needed and not needed, and the number of reachable
declarations, saying whether the target is counted.
