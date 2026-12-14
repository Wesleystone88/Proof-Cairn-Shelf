# Proof Microscope v0.1 data contract

Untested handoff for the ladder data builder. Write `data/ladder.json` as UTF-8 JSON. Write the same object in `data/ladder.js` as the assignment `window.MICROSCOPE_DATA = <JSON>;` followed by LF. Load the latter as a classic local script before `microscope.js`. Use the same serialization both times. The HTML never loads the sample. Keep the layout fixture out of the published directory.

## Inputs and identity

`path_find.Paths` supplies target reach, shortest hops and routes. Its first-user tree does not enumerate all direct edges. Use `spine.IndexGraph.uses` for the complete direct edge set and its dominator calculation for regions. Use `path_find_readable.Paths.how` with an actual used constant and user, and its route folding for display names. `reading_list.ReadingList.split` supplies the statement reading list. `index_read.Index` supplies declaration rows, name resolution, expression rows, exact line bytes and the two source fingerprints. The spine module is a draft in `specs/spine-draft/spine.py:117–162`. Adoption of that tool is a builder prerequisite.

`samples/ladder/ladder-data.json` supplies source spellings, the exact statement fragment, tactics, captured goals, kernel terms, axiom lists and the source-file digest. The page follows the ladder viewer's selectable pegs, move/goal pairing and separate kernel-term display. It uses local serif and monospace fallbacks. The frozen tools do not supply a checked translation, inferred notation, or a per-declaration trust rating from a successful graph walk. The page leaves those unavailable. Scope is the frozen ladder benchmark, plus its reached library rows. It is not a request to enumerate every unrelated Lean constant.

## Wire types and producers

All fields below are literal JSON keys. Each record has the keys listed unless designated optional. `id` always means a string local to this index fingerprint. Use `d:<decimal row>` for a declaration, `e:<from-row>:<to-row>` for a direct edge, `g:<target-row>:<head-row>` for a group and `r:<zero-based export line>` for a receipt. Expression ids are JSON integers, local to the same index. A single declaration row represents the whole inductive block. Never use a pretty name as an identity. The hand-authored fake fixture has its own mnemonic ids.

| Top-level field | Type and producer |
|---|---|
| `format` | Literal string `pcs-microscope/0.1`, assigned by the builder. |
| `fake` | Optional boolean. Omit or use false on real output. True labels the complete layout artifact. |
| `source` | Object described below. |
| `target` | Node id of the initial `Ladder.odd_meets_gauss` row from `path_find`. It must have a view. |
| `nodes`, `edges`, `groups`, `receipts`, `views` | Arrays of the records below. Identity is unique within each array. |
| `translations` | Empty array in this version. No checked sidecar producer is used. |

**Source.** `export_fingerprint` is `index_read.Index.source["sha256"]`. `index_fingerprint` is `Index.fingerprint`. `tool_fingerprint` is a recorded producer digest if supplied alongside the tool output, otherwise null. It cannot be filled with the index digest. `ladder_sha256` and `lean_version` are verbatim `source_sha256` and `lean_version` from ladder-data.json. `theorems` counts its theorem items, and `moves` sums the lengths of their recorded move lists. Use null if the source is incomplete. Digests are full lowercase SHA-256 hex strings. Use null for unavailable individual source fields.

**Node.** `id`, `name` and `kind` come from `index_read`'s declaration row and first constant name. `origin` is `ladder`, `library` or null. Establish ladder membership by joining the source inventory to export identities. Require independent source provenance for library membership; a name outside the list is not enough. `source_line` is the one-based item.line of the ladder source file, or null. `statement` is the exact `statement_src` fragment from the joined ladder item, or null. `notation` is a recorded mathematical rendering if supplied by that source, otherwise null. `status` is an exact existing check description identifying both the check and its scope, or null; `captured_by_lean` alone does not establish a shelf trust level. `receipts` is an array of receipt ids from `index_read`, or null. `expression` contains the Level 4 record below, or null. Use null for library expression payloads.

**Level 4.** `source`, `kernel_term`, and `axioms` copy the joined ladder item's fields, with types string, string and array of exact name strings respectively. `moves` preserves the original order. Each entry has `move` (source tactic text), `line` (source line), and `goal_before` (corresponding `goals_before` entry if present). Preserve nulls including missing captures. `statement_roots` and `proof_roots` are arrays of original expression ids from `index_read`; for blocks use all member types and all recursor rule right-hand sides respectively. `rows` is a bounded or complete array of records from `index_read`. Each has `id`, `kind` (export tag), `children` (ordered expression ids), `name` (referenced constant/projection name or null), and `declaration` (its defining node id when in the dataset, otherwise null). A retained child id need not have an expanded row in a bounded slice. Null for unavailable roots, rows or moves, and [] for a known empty set. A bounded row list preserves every direct child id of every listed row. No source proof is generated. On this offline ladder page, on demand means materializing the details only when opened.

**Edge.** `id`, `from` (user), `to` (dependency) and `kind:"uses"` are from the full direct-use walk in `spine` on the `index_read` rows. Emit one edge per distinct pair, excluding same-block uses. `via` is `"via statement"`, `"via proof"` or null. Use `path_find_readable.how` on witnessed names; as in its route policy, prefer statement when the pair has a statement witness. A proof label describes this direct use. `witness` is a short source locator from `index_read` for that use (for example the expression id, used name and user root), or null. `receipts` holds exact line-receipt ids when available, or null. A user's declaration line alone is not a witness for a particular direct use. The UI can also inspect its original declaration receipt separately.

**Receipt.** `id`, `line` (zero-based export line, **not** the ladder source line), and `sha256` (lowercase SHA-256 of the exact original line bytes, including its terminating LF). Rebuild/read exact bytes with `index_read`, including exceptions; compare the byte interval to the original export in the builder checks. For a declaration `decl_line` omits LF; append it exactly once. Evidence is limited to reached rows for emitted targets, as in Addendum 1. No original export text, page digest or byte offsets are shipped. An unavailable receipt is null on its owner, never a made-up receipt record.

**Group.** `id`, `head`, `members`, `inputs`, `outputs` and `incident_edges` are supplied by the builder using `spine` and actual direct-use edges for this target's reachable graph. All but `id` and `head` are arrays of distinct ids. `members` is exactly the head's dominator subtree, including the head. `inputs` are outside declarations used by members. `outputs` are members used from outside, plus the designated target if inside. `incident_edges` includes every internal and crossing edge of this target graph that touches a member. Check equality of computed exits to the singleton head **before** emitting the group. Every group uses the fixed visible label “structural: dominator region (not a mathematical argument)”. Nested groups are allowed. At most one of two overlapping groups is collapsed at a time.

**View.** One record per selectable target theorem. Its `id` is the node id of that target. `hops` maps every inventoried node id to the shortest distance from this target from `path_find`, zero for the target, null for known unreached declarations. Unknown classification must not be written as unreached: omit its map entry when the source walk is unavailable. Never infer reach from the screen. `reached_excluding_target` counts all reached declaration rows except the target, including known library rows. `required_ladder_theorems` counts reached ladder-source theorem rows other than the target; `unreached_ladder_theorems` counts inventoried ladder theorems outside reach. Counts use `path_find` plus the joined ladder theorem inventory. Use null until known.

`groups` in a view lists group ids for that target. `reading` maps inspected node ids to arrays of node ids from `reading_list`, with known empty [] and null or absent for unavailable. `routes` maps node ids to `{nodes, edges, folded}` or null. Use one shortest path from `path_find` in dependency-to-target order. Each edge id names the original opposite-facing user→dependency edge. A target route is a singleton with no hops. `folded` is the display-name sequence from `path_find_readable` on that same route, or null. Retain canonical ids even if folding merges labels. Same-block names share their declaration row; suppress within-row identity hops in the canonical route. No route or boundary is calculated by the browser.

**Serialization.** Emit arrays in index row order where the input is a set (edges by from then to; groups by target then head; receipts by line). Keep original order for moves, expression children, folded labels and routes. Sort object keys deterministically. Preserve empty versus unavailable values. Never inject clocks, local paths, sample records or hardcoded benchmark counts. Validate all references, counts, source joins, boundary sets and edge witnesses against the frozen inputs before publishing.

## Optional fields for a chain of a large proof

Added 8 December 2026 (`chain_data.py`; `data/rh-main-chain.js`, read by `rh.html`). The format string is unchanged,
and the ladder data has none of these fields.

**What the data holds.** The roots listed in `rh-roots.tsv` and the declarations on one shortest route from the first
root to each of them, nothing else. `edges` is every direct use between two of those. `groups` is empty: regions are
not built, and a root's region size is quoted from the committed results. There is one view. Its `reading` is empty,
and `required_ladder_theorems` and `unreached_ladder_theorems` are null, as are the source's `ladder_sha256`,
`theorems` and `moves`; `lean_version` is the export's own. Nodes have `status: null` and `expression: null`;
`origin` is `library` for a declaration outside the proof's own modules (by the module list) and null otherwise.
`statement` is the source's text from the keyword to `:=` or `where`, and `source_line` its first line.

**`page`** (its presence makes the viewer a chain page): `walk` (node ids of the trunk, top first), `sides` (a trunk
node id to the side heads whose immediate dominator it is), `pin`, `inputs` (SHA-256 of each input file, LF line
ends), `links` (`text`, `url`) and `record` (`text`, `url`: the pre-registrations and results of the builds; addresses
are at a commit, except the newest results page, which is written after its build).

**`captions`** on every node. All are quotations or facts of the graph; none is a check.

| Field | Meaning |
|---|---|
| `title` | the name without a `_private` marking, for display |
| `role`, `atlas`, `region` | `trunk`, `side` or `between`; the atlas's node number and region size, null for `between` |
| `module` | the module that defines it |
| `source_url`, `lines` | the file at the pinned commit, with the statement's lines when they are known; a library file without lines otherwise; null for a package with no link |
| `scope_note` | true if the file has `variable`, `include` or `omit` lines above the statement |
| `statement_note` | why no statement was copied, or null |
| `labels` | `source`, `label`, `url`, `found_at_pin`, from `results/heavy-branch-labels.json`; a label that quotes a file with no fixed version also has `copy` (`read` and `again`: `date`, `pages`, `bytes`, `sha256`; `page`, `page_again`), from `cited-files.json` |
| `restatements` | `heading`, `text` (Dot's, verbatim), `from`, `from_url`, `codex` (the verdict word or null), `codex_review`, `codex_reason` (one sentence of Codex's own text, unchanged, or null), `codex_url` (the review at the row it came from, or null), and for one restatement `limit` (`text` Codex's own words about what the restatement leaves out, `by`, `review_url`, `source_url` to the Lean lines it names) |
| `check_url`, `check_has_statement` | a link that opens a GitHub issue from `.github/ISSUE_TEMPLATE/step-check.md` with the name, the repository and commit the statement comes from, the proof edition's pin, the statement, and the reading questions (including whether the visitor had seen a summary or verdict), and none of the labels, restatements or Codex's words; the statement is left out if the link would pass 7,500 characters |

Links are opened only if their scheme is `https:`.
