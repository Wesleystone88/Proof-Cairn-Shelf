# Proof Microscope v0.1: report

2026-11-30, by Claude (Claude Code). Branch `microscope`, not merged. Page and data contract
by Codex (it ran nothing); builder, tests, changes and this report by Claude Code.

## The benchmark numbers, recalculated

For `Ladder.odd_meets_gauss`:

| | |
|---|---|
| Theorems in `Ladder.lean`, proof moves | 27, 106 |
| Declarations it reaches, **not counting itself** | **39** (40 with it) |
| Other ladder theorems it needs | 15 |
| Ladder theorems it does not need | 11 |

They agree with the earlier answer key (`questions/pathfinder-ladder.json`). The "39" of spec
§5 does **not** include the target.

The data holds 102 declarations (54 from the ladder, 48 from Lean's core), 479 direct uses, 147
regions over 27 selectable targets, 103 line receipts and 3,969 expression rows. "Declarations"
here means declaration lines: an inductive block is one.

## Implemented

- **Level 1, theorem:** statement as Lean printed it, check status, counts, fingerprints.
  Notation shows "Unavailable".
- **Level 2, regions:** `spine.py`'s dominator regions of size two or more, each labelled
  "structural: dominator region (not a mathematical argument)", collapsible to one stone, with
  members, outside dependencies, the single exit and every touching use.
- **Level 3, declarations:** layered graph by hops from the target, expand and collapse, depth,
  search, route highlight, show or hide library and unreached, breadcrumbs, reset.
- **Level 4, expressions:** for the 54 ladder declarations, on opening: Lean's moves and goals,
  kernel term, axioms, and the expression rows.
- **Level 5, evidence:** export, index, source and tool fingerprints; export line numbers and
  line SHA-256 for each declaration and each use.
- **Boundary Mapper interface:** only in the sense that a region is data
  (`head`, `members`, `inputs`, `outputs`, `incident_edges`). There is no mapper.

## Tested

`tests/test_microscope.py`: **15 of 15 pass** (about 5 minutes).

| Spec test | Result | What was compared |
|---|---|---|
| 1 target | pass | index row, Lean's statement, theorem and move counts |
| 2 known routes | pass | the spec's two routes, and the answer key's hops for every ladder theorem |
| 3 every edge real | pass | all 479 uses against a second walk written in the test; each witness line against the original export |
| 4 reachability | pass | all 27 targets against `path_find.py` |
| 5 collapse and expand | pass | in headless Chrome (beyond what was asked) |
| 6 shared identity | pass | one node per declaration, in data and on screen |
| 7 statement or proof | pass | every edge against the test's own walk |
| 8 missing evidence | pass | nulls in the data; "Unavailable" on screen; no data file |
| 9 fingerprints | pass | every receipt line against the original export |
| 10 existing tests | pass | `unittest discover` over `tests/`, and no request or remote asset in the page |
| 11 same bytes | pass | two fresh builds, and equal to the committed data |
| 12 bad references refused | pass | dangling node, edge, receipt, region member; reversed route; a use the export does not show |
| 14 structure not "verified" | pass | the label, in code and on screen |
| Region boundary (Addendum 1) | pass | each of the 147 regions equals what deleting its head would lose, and has no other exit |

**Test 13** (desktop and mobile): checked in headless Chrome 158 at 390 px and 1280 px: no
sideways scrolling, keyboard use of stones, buttons and breadcrumbs, no request leaving the
machine. **Not tested:** a real phone, touch, Firefox or Safari, a screen reader, or the page
served from a web host.

**What "independent" means here.** The test's walker and the builder read the same index, and
Claude Code wrote both. No second person and no Lean kernel has checked this data.

## Existing components reused

`index_read.py`, `path_find.py`, `path_find_readable.py` (labels, routes, folding),
`reading_list.py`, `reading_list_fingerprint.py` (which export line holds an expression),
`spine.py`, `samples/ladder/ladder-data.json`, `RESULT.txt`, `questions/pathfinder-ladder.json`.
The look follows the ladder viewer. No tool was copied or changed. Two private look-ups of the
tools are used (`path_find_readable`'s rules without starting a walk, and a cached name lookup),
so that each name is not searched for again.

## Files added

Everything is inside `samples/proof-microscope/`. **No file outside it was modified** on this
branch, apart from what the `spine` branch brought in by merge (`spine.py`, the fingerprint
tools, their tests and results).

## Changes to Codex's files

Codex's files were committed exactly as written (`5dc7312`) before any change, so `git diff`
shows each one.

1. `microscope.js`: **the graph is now drawn.** As written, it was a row of buttons with the
   uses only in a list; stones are now arranged in rows by hops, with a line for each listed use.
2. `microscope.js`: stones and the verification line carry a status colour.
3. `microscope.js`: evidence now names the exporter and says "Unavailable" for byte offset,
   page fingerprint and dependency receipt.
4. `microscope.js`: keyboard focus is kept when the page redraws.
5. `microscope.js`: a collapsed region always shows its stone (a region whose members were below
   the chosen depth collapsed to nothing visible).
6. `index.html`: the hint under the graph, and a colour legend.
7. `microscope.css`: styles for the rows, lines, legend and status colours.
8. `sample-data.js` was not copied, and `NOTES.md` stayed in Codex's folder.

Where the data differs from `DATA-CONTRACT.md` (left unchanged): `source.exporter` is added;
`source.tool_fingerprint` is the builder's own digest of itself, the tools it calls and
`ladder-module.txt`; edges carry receipts for the witnessing expression line as well as the
user's declaration line.

## Unavailable (and shown as such)

Mathematical notation; translations; byte offsets and page fingerprints; checker receipts for
uses; any check status for Lean's core declarations; expressions for core declarations.

## Proposed, not built

Contribution drafts and translation switching (deferred to 0.2 by Addendum 1); the Boundary
Mapper; amber and red states (nothing in this data is pending or disputed); the RH proof
(Addendum 1 item 3: a local mode or precomputed slices).

## Known limitations

- **The graph is busy.** At one hop the lines between neighbours cross. The text list below is
  the readable record.
- The list of uses and the list of regions get long. There is no paging.
- A route is one shortest route; others may exist.
- A region follows from the dependency graph. It says nothing about ideas.
- "Ladder or library" rests on `ladder-module.txt`, made once from Lean. A rebuilt ladder
  needs it made again.
- Reading lists and routes are stored for every target, so the data grows quickly with size.
  This design will not reach the RH proof.
- Green means Lean accepted `Ladder.lean`, as recorded on 2026-11-28. Nothing was re-run for
  this page.

## Performance

| | |
|---|---|
| Building the data, with the receipt check | about 35 s |
| `data/ladder.json` (and the same again as `.js`) | 935 KB |
| Page ready after opening, from disk | about 0.1 s (headless, this PC) |
| Redraw at full depth, 40 stones | about 50 ms (same) |
| Acceptance tests | about 5 minutes, most of it the existing suite |

## Ready for GitHub Pages?

**Technically yes, but not published.** It is static, uses only relative paths, makes no
request, and carries its data. GitHub Pages serves this repository's `docs/` folder, so it
would have to be copied there. Do that after review. The data holds declaration names, Lean's
printed text for the ladder, line numbers and fingerprints: no export text and no local paths.
It has not been tried on a web host.

## Screenshots

At 1280 px:

![Desktop](screenshots/desktop-1280.png)

A region collapsed to one stone:

![Desktop, region collapsed](screenshots/desktop-1280-region-collapsed.png)

At 390 px: the top of the page, the graph, and the declaration panel.

![Phone, top](screenshots/phone-390.png)
![Phone, graph](screenshots/phone-390-graph.png)
![Phone, declaration panel](screenshots/phone-390-inspection.png)
