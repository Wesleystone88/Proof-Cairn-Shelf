Proof-Cairn-Shelf — Proof Microscope v0.1

Directed by: Timothy Wesley Stone Underwood
Proposed and specified by: ChatGPT (OpenAI)
Status: Implementation proposal

1. Objective

Build an interactive mathematical investigation interface called Proof Microscope.

The microscope must allow a contributor to navigate from a mathematical theorem through its dependencies, internal expressions and original evidence using one continuous, expandable graph.

It is an investigation interface over Proof-Cairn-Shelf, not a replacement for any existing component.

2. Non-negotiable constraints

- Read the current repository before implementing anything.
- Preserve all existing tools, fingerprints, artifacts and verification rules.
- Do not change the canonical index format.
- Do not duplicate functionality already provided by the path finder.
- Do not modify the original proof or export.
- Do not assign verification status independently of the shelf.
- Never present an inferred mathematical grouping as a verified mathematical argument.
- Keep the first implementation separate from production infrastructure.
- Record failures, limitations and assumptions.

3. Repository discovery

Inspect the current versions of:

- "README.md"
- "FRAMEWORK.md"
- "INDEX.md"
- "STAGE4.md"
- "STONES.md"
- "samples/ladder/"
- "samples/translator/"
- "samples/proof-engine/"
- "results/pathfinder-ladder.md"
- Existing index readers, path-finding tools and receipt checkers.

Identify the actual data formats, callable interfaces and available evidence.

Do not assume that a planned feature has been implemented.

Before building, produce a short inventory of what can be reused, what is missing and what must be added.

4. Proposed placement

Create a standalone prototype:

samples/proof-microscope/
├── README.md
├── SPEC.md
├── index.html
├── microscope.css
├── microscope.js
├── build_data.py
├── data/
│   └── ladder.json
└── tests/
    └── test_microscope.py

Adjust these paths only if the existing repository conventions provide a better fit.

The first version should be a static browser application, compatible with GitHub Pages, without requiring a backend or external JavaScript framework.

5. First benchmark

Use the existing Odd Ladder proof.

The repository previously reported:

- 27 theorems.
- 106 proof moves.
- 15 Ladder dependencies required by the target.
- 11 other Ladder theorems not required.
- 39 reachable declarations including Lean core and the target.

Recalculate or extract these values from the current repository artifacts. Do not hardcode them as assumed truth.

Use "Ladder.odd_meets_gauss" as the initial target.

The previously reported dependency routes include:

add_right_comm
    → succ_mul
    → gauss
    → odd_meets_gauss

add_zero
    → add_comm
    → add_left_comm
    → gauss
    → odd_meets_gauss

These are initial regression references, not the complete dependency graph.

6. Five investigation levels

Level 1 — The theorem

Display:

- The selected theorem.
- Its exact formal statement.
- Mathematical notation, where available.
- Source fingerprint.
- Existing verification status.
- Number of reachable dependencies.

The user starts here.

Level 2 — Mathematical arguments

Display candidate groups of related declarations.

Each group should expose:

- Internal declarations.
- External dependencies.
- Exported conclusions.
- Reason for grouping.
- Whether the grouping is structural, human-reviewed or formally reconstructed.

This is the future integration point for the Mathematical Boundary Mapper.

If the mapper is not implemented, use explicitly labelled experimental structural groups or leave this layer unavailable.

Level 3 — Formal declarations

Display the actual declaration dependency graph.

Allow the user to:

- Select a declaration.
- Expand its dependencies.
- Collapse explored branches.
- Highlight routes to the target.
- Distinguish project declarations from library declarations where provenance permits.
- Show reachable and non-reachable declarations relative to the selected target.

Preserve shared dependencies. Do not duplicate one declaration into several apparently independent objects.

Level 4 — Expression trees

Expand a declaration into its internal formal expression structure.

Where available, expose:

- Expression IDs.
- Expression types.
- Child references.
- Statement expressions.
- Proof expressions.
- Referenced names and declarations.

Load these details on demand rather than displaying every expression at once.

Level 5 — Evidence

Expose the original evidence supporting the selected object or relationship.

Where available, display:

- Export line.
- Byte offset and length.
- Page fingerprint.
- Export fingerprint.
- Dependency receipt.
- Checker result.
- Tool and version information.

Provide the actual evidence or clearly state that it is unavailable.

Never fabricate a receipt.

7. Core interaction

The microscope must behave as one continuous investigation environment.

Selecting a stone reveals its internal structure. Expanding a dependency reveals the next layer without losing the current investigation path.

Required controls:

- Target theorem selector.
- Expand and collapse.
- Investigation depth.
- Search declarations.
- Highlight dependency path.
- Show or hide library declarations.
- Show or hide non-reachable declarations.
- Reset view.
- Navigation breadcrumbs.
- Evidence inspection panel.

The user must always be able to return to the parent object.

8. Visual identity

Use the established Proof-Cairn-Shelf metaphor.

- A stone represents an identifiable piece.
- A cairn represents accumulated contributions.
- A shelf represents persistent storage.
- Connections represent actual dependencies.
- A trail represents an investigation path.

Use natural stone-inspired shapes, warm ivory, charcoal, slate and muted earth tones.

Use restrained status colors:

- Green: checked evidence, with the exact check identified.
- Amber: pending investigation.
- Red: disputed result.
- Gray: unexamined or unavailable.

Do not use green to imply mathematical correctness when only a structural check has passed.

Avoid generic futuristic dashboards, excessive animation and decorative mathematical symbols.

The interface should resemble a mathematical research instrument.

9. Data contract

Build a derived visualization artifact from the existing repository data.

The following is a conceptual schema, not a replacement for the canonical shelf format:

{
  "format": "pcs-microscope/0.1",
  "source": {
    "export_fingerprint": null,
    "index_fingerprint": null,
    "tool_fingerprint": null
  },
  "target": null,
  "nodes": [],
  "edges": [],
  "groups": [],
  "receipts": [],
  "translations": []
}

Each node should have a stable identity, object type, source reference and available metadata.

Each edge must identify its source, destination, relationship type and supporting evidence where available.

Each group must identify its members, boundary and grouping method.

Missing information remains missing. Do not substitute invented data.

10. Boundary Mapper integration

Reserve an optional interface for candidate mathematical regions.

For a dependency graph G = (V, E), let B be a selected region.

Record:

- B: declarations inside the region.
- I(B): dependencies entering the region.
- O(B): conclusions leaving the region, including designated targets.

The microscope should allow the user to collapse B into a single visual stone and expand it again.

Collapsing a region must not delete its members, dependencies or evidence.

A structural region is not automatically a mathematical argument. Formal reconstruction remains a separate operation.

11. Translation integration

Where checked sidecars exist, allow switching between:

- Original Lean.
- Mathematical notation.
- Plain language.

Display the translation's actual review status and statement fingerprint.

If no translation exists, show that it is unavailable.

Do not silently generate a translation and present it as an established artifact.

12. Contributor integration

Provide an optional contribution draft action.

A user investigating a declaration or region should eventually be able to prepare:

- A question.
- A dependency observation.
- A proposed mathematical grouping.
- A translation.
- A disputed result.
- A reconstruction proposal.

The draft must preserve the target identity, source fingerprints and relevant evidence.

For v0.1, export a local contribution draft only.

Do not automatically publish contributions, modify the shelf or raise verification levels.

13. Scalability

The Odd Ladder is the first benchmark, not the final scale.

The architecture must eventually support the enormous RH export without attempting to load billions of expressions into the browser.

Design around:

- On-demand expansion.
- Bounded neighborhoods.
- Lazy loading.
- Stable node identities.
- Indexed lookups.
- Collapsible regions.
- Shared dependency references.

The browser should receive only the portion currently being investigated.

Do not attempt full RH integration in v0.1.

14. Acceptance tests

The prototype must demonstrate:

1. The target theorem is correctly identified.
2. Known Odd Ladder dependency routes match the existing answer key.
3. Every displayed dependency edge corresponds to actual source data.
4. Reachable and non-reachable classifications agree with the existing path finder.
5. Expanding and collapsing regions preserves the underlying graph.
6. Shared declarations retain the same identity.
7. Statement and proof dependencies remain distinguishable where supported.
8. Missing evidence is visibly identified.
9. Source fingerprints remain unchanged.
10. Existing repository tests continue passing.
11. Repeated data generation produces deterministic output.
12. Fabricated or invalid dependency references are rejected.
13. The static interface works on desktop and mobile.
14. Experimental groupings are clearly distinguished from verified results.

15. Implementation sequence

Phase A — Inspect

Read the repository, identify reusable interfaces and report the current state.

Phase B — Extract

Generate a deterministic visualization dataset from the existing Odd Ladder artifacts.

Phase C — Visualize

Build the interactive declaration graph with navigation, path highlighting and an inspection panel.

Phase D — Investigate

Add expression expansion and original evidence inspection where the existing artifacts support them.

Phase E — Group

Add reversible structural grouping and the optional Boundary Mapper interface.

Phase F — Validate

Run the acceptance tests and existing regression tests. Record results and limitations.

Phase G — Present

Provide a standalone working demonstration, documentation and screenshots.

Do not merge into the core framework until the prototype has been reviewed.

16. Required final report

Report:

- Files added.
- Existing components reused.
- Files modified and why.
- Tests run and their actual results.
- Unsupported investigation levels.
- Known limitations.
- Performance measurements.
- Instructions for running the prototype.
- Whether the prototype is ready for GitHub Pages.

Distinguish implemented, tested, proposed and unavailable functionality.

Guiding principle

The shelf preserves the knowledge.

The cairn represents the collective work.

The microscope lets us investigate it.

Build an instrument for understanding mathematical proofs, not merely a graph for displaying them.

---

## Addendum 1 (2026-11-30): changes for version 0.1, by Claude at Timothy's request

Everything above is unchanged, as Timothy wrote it with ChatGPT. The points below apply to
version 0.1. Where they differ from the spec above, they take precedence. Anything not
mentioned here stands as written.

1. **Build on what already exists; don't build beside it.** Reuse, and don't re-implement:
   - `samples/ladder/ladder-viewer.html` and `ladder-data.json`: Lean's own goals, moves,
     kernel terms and axiom lists for the Odd Ladder, for Levels 1 and 4.
   - `tools/path_find.py`: reachability and shortest routes.
   - `tools/path_find_readable.py`: "via statement" or "via proof" on each hop, and helper
     names folded into their parents (acceptance test 7).
   - `tools/reading_list.py`: the definitions behind a statement.
   - `tools/spine.py`: dominator regions.
   - `tools/index_read.py`: export lines and fingerprints, for Level 5.

   The browser only displays. Every node, edge, region, route and receipt comes from
   `build_data.py`, which calls these tools. Nothing is recomputed in JavaScript.

2. **Level 2 uses spine regions, marked as experimental structure.** A spine region is
   headed by a declaration *d* and holds everything *d* dominates. It has a property that
   follows from the definition: no declaration outside the region uses one inside it,
   except *d* itself. So **O(B) = {d}**, and I(B) is whatever the region's members use
   outside it. That makes it a sealed box with one door, and a natural first Boundary
   Mapper.
   - `build_data.py` checks that property for every region it emits.
   - Label every region "structural: dominator region (not a mathematical argument)".
   - Real arguments can have several exits. A spine region is one kind of candidate, not
     the whole answer.

3. **Scale.** Version 0.1 is static and covers the ladder only. GitHub Pages will never
   host the RH index (14.5 GB). The RH microscope comes later in one of two forms:
   - a **local mode**: a small server on the user's own machine that reads their copy of
     the index;
   - **precomputed slices**: the spine tree (a few MB), the largest regions, and routes
     people have asked for.

4. **Scope of version 0.1.**
   - **Levels 1, 3 and 5** on the ladder.
   - **Level 2** from spine regions, marked experimental.
   - **Level 4** on demand, for the ladder's own declarations only.
   - **Deferred to 0.2:** contribution drafts (§12) and translation switching (§11). For
     now, the translation panel says "no checked translation yet".

5. **Recalculate the benchmark numbers.** §5's "39 reachable declarations including Lean
   core and the target" came from a report that said the theorem "needs 39 declarations".
   Recalculate it, and say plainly whether the count includes the target.

6. **Test 13:** take screenshots at 390 px (phone) and 1280 px (desktop) widths, and put
   them in the report.

7. **Placement.** Put it in `samples/proof-microscope/`, with this file as `SPEC.md`. Keep
   it on its own branch and don't merge it until Timothy has reviewed it.

8. **Evidence for the ladder** comes from the ladder's index and its lean4export export.
   That export is 348 MB because it includes Lean's core, so it stays out of the repository.
   `data/ladder.json` carries only these, for the declarations that are reached:
   - export line numbers;
   - each line's SHA-256;
   - the index fingerprint and the export fingerprint.
