# Proof-Cairn-Shelf, stage 5 (plan): many shelves, one catalogue

**Historical plan.** The expectations below retain their original wording. STONES.md gives the current rules and the two cairn totals.

| | |
|---|---|
| Date | 2026-11-30 (early morning) |
| Written by | Claude (Anthropic; Claude Opus 5.5), at Timothy Wesley Stone Underwood's request |
| Idea by Timothy | *"we now need a way to hold multiple shelves an know whats where organized... imagine the whole mathlib with its own shelves... Everyone's Cairns imported"* |
| Status | **A plan. Nothing in it has been built yet.** Version 0 (§7) waits for the cuts of JOBs 8 and 9. Its second shelf is the Odd Ladder's export; Mathlib comes in version 1. Its expectations are written down in §7 before anything is built. |

## 1. Why now

Until now there was one proof on the shelf: the RH export, at Lean 4.33.1. Tonight's jobs
add a second one, all of Mathlib at Lean 4.36.0, plus cuts made from both. Contributors
are about to start laying stones. With two proofs, several cuts and more than one person,
"what is where, and who checked it" needs an answer you can look up, not remember.

## 2. The picture: a library building

- **A shelf is one proof at one version.** RH on Lean 4.33.1 is one shelf. All of Mathlib
  on Lean 4.36.0 is another. The same theorem on two versions sits on two shelves, because
  its fingerprint differs. (This is FRAMEWORK.md §12: "one shelf per (source commit,
  toolchain) pair".)
- **Every item on a shelf has a fingerprint label.** Items are the piece kinds of
  FRAMEWORK.md §5: export, index, question, answer, run, check, dispute. The shelf holds
  the labels (small JSON records). Big files live on mirrors (FRAMEWORK.md §11).
- **A cut is a photocopy of selected pages,** stamped "copied from item X by tool Y, with
  these roots". It stays on the same shelf as its original, because it has the same
  source and toolchain (FRAMEWORK.md Addendum 3, "derived from").
- **Sections divide a shelf.** Mathlib's shelf gets Algebra, Analysis, NumberTheory and so
  on, by module. Sections need a name-to-module map, so they come after version 0.
- **The card catalogue is at the door.** One small file lists every shelf: which proof,
  which version, which fingerprints, where the big files live, and how far each item has
  been checked.
- **Everyone's cairn is a view, not a second pile.** Every run and check already records
  who made it. A person's cairn is "every checked stone with their name on it, across every
  shelf", gathered by a tool. Nobody copies stones around by hand.

## 3. What already exists and is reused

| Already built or written | Where | Used for |
|---|---|---|
| Content-addressed store: bytes kept under their SHA-256, never overwritten | `tools/shelf.py`, MVP.md §2 | Every record in this plan |
| Record kinds `manifest`, `question`, `answer`, `run`, `check`, canonical JSON, `schema: 1` | MVP.md §3 | Items on a shelf |
| `exchange`: copy objects by hash, verify each on arrival | `tools/shelf.py` | Importing someone else's shelf |
| Levels VOID, SINGLE-RUN, POINT-CHECKED, REPLICATED, LEAN-CONFIRMED, DISPUTED | FRAMEWORK.md §8.2 | The status column of the catalogue |
| Stones, and "credit comes after a check" | STONES.md | Cairn pages |
| pcs-index/1 and its fingerprint | INDEX.md | The index item of each shelf |

Stage 5 adds **no new kind of trust**. It adds a way to find things.

## 4. The new pieces

### 4.1 A shelf record

A new record kind, `shelf`, canonical JSON like every other record:

```json
{
  "schema": 1,
  "kind": "shelf",
  "slug": "rh-alpoge@lean-4.33.1",
  "title": "Alpöge's Lean proof of RH and GRH for Dirichlet L-functions",
  "source": { "archive_sha256": "<from Sutherland's SHA256SUMS>", "mirror_repo": "https://github.com/Deicyde/riemann-hypothesis", "mirror_commit": "<hash>" },
  "toolchain": "leanprover/lean4:v4.33.1",
  "roots": ["riemannHypothesis", "riemannZeta_eq_zero_re", "LFunction_ne_zero_of_half_lt_re", "LFunction_eq_zero_re", "LFunction_eq_zero_re_of_isPrimitive"]
}
```

- The shelf's **identity is the SHA-256 of this record**. The slug is a human handle for
  folder names and links, and two shelves may never share a slug.
- `roots` is optional. It lists the theorems an export was made from, when it was made
  that way. A whole-library shelf like Mathlib has none.
- A shelf record says **what** the shelf is about, never what is on it. Items point to
  their shelf; the shelf does not list its items. That way the shelf record never changes
  when items are added.

### 4.2 Items point to their shelf

Every manifest (MVP.md §3) gains one field, `shelf`: the shelf record's hash. A cut's
manifest also gains `derived_from`:

```json
"derived_from": { "piece": "<sha256 of the original export>", "tool": "<sha256 of cut_export.py>",
                  "rule": "lean4export closure (types, values, whole inductive blocks, Eq and Quot, literal support)",
                  "roots": ["Nat.exists_infinite_primes"] }
```

### 4.3 The catalogue

- `CATALOG.json`: canonical JSON, committed, **generated** by `tools/catalog.py` from the
  records. Never edited by hand.
- `CATALOG.md`: the same, for people, also generated. One table per shelf: item, kind,
  fingerprint (first 12 hex digits, with the full one in the JSON), size, level, mirrors,
  who made it, and who checked it.
- `python -I tools/catalog.py check` re-hashes every item it can find locally and prints
  OK, MISSING (no local copy, which is not an error) or CORRUPT (wrong bytes, which is an
  error) for each one.

### 4.4 Folders

```
shelves/
  rh-alpoge@lean-4.33.1/
    shelf.json            the shelf record
    items/                one manifest per item, named <kind>-<first 12 hex>.json
  mathlib@lean-4.36.0/
    shelf.json
    items/
cairns/
  Wesleystone88.md        generated
CATALOG.json              generated
CATALOG.md                generated
```

**Nothing that is already published moves.** `results/`, `questions/` and the stage files
stay where they are. Manifests point at them by path **and** fingerprint, so a link never
silently changes meaning.

### 4.5 Twins across shelves (later than version 0)

The same name on two shelves (for example `Nat.exists_infinite_primes` on Mathlib 4.36.0
and on the RH shelf) can be recorded as a **twin link**. A twin link says only "these two
shelves both define this name". It never claims the two are the same (FRAMEWORK.md §5.3).
It's useful for side-by-side routes.

### 4.6 Sections (later than version 0)

A `sections` item maps each declaration name to a module, and groups modules into sections
(`Mathlib.NumberTheory`, `Mathlib.Analysis`, ...). Two ways to make one, from the
2026-11-29 research:
- **Exact:** a short Lean program run in the build environment of the export, printing each
  constant's module (the model is Mathlib's `scripts/export_crossrefs.lean`). This is a
  natural stone for anyone who has the build.
- **Partial, free:** private names spell their module (`_private.<Module>.0.<name>`).

The section item records which way it was made, so nobody mistakes a partial map for an
exact one.

### 4.7 Cairns, and importing other people's

- `tools/catalog.py cairns` writes `cairns/<handle>.md` for each contributor: every run and
  check made by that handle, its shelf, its level, and links. A stone appears **only once
  something has checked it** (STONES.md rule 1). Self-made runs that nobody has checked are
  listed separately as "laid, waiting for a check".
- **Importing someone's cairn:** a contributor keeps records in their own fork or repo. An
  import is `shelf.py exchange` from their records, plus one catalogue entry naming their
  repo and commit. Imported records are **claims until they validate**: the hashes must
  resolve, the references must check, and handles are claims, not authentication (MVP.md §3).
  A pull request from their GitHub account is the practical proof of who they are.

## 5. Rules

1. Identity is the fingerprint, and only the fingerprint.
2. The catalogue holds labels, never payloads.
3. Generated files (`CATALOG.*`, `cairns/*`) are never edited by hand. Regenerating them
   from the same records gives byte-identical files.
4. Nothing published moves. New records point at old files by path and fingerprint.
5. A twin link is never a claim of sameness.
6. Imported records are claims until they validate.
7. Every shelf, item and stone keeps its level from FRAMEWORK.md §8.2. The catalogue never
   shows a level that its records don't support.

## 6. What this is not

- Not a website (yet). GitHub renders `CATALOG.md` and the cairn pages. A page on GitHub
  Pages can come later and would read `CATALOG.json`.
- Not a host for big files. Mirrors are listed, not provided. Who pays to keep a 61.6 GB
  copy is still open (FRAMEWORK.md Q4).
- Not a judgement about any proof's mathematics. A level says what was checked, on which
  file, with which tool.

## 7. Version 0: the smallest real test

**Waits for:** the cuts of JOBs 8 and 9. Changed on 30 November, before this file was
committed: the Mathlib export turned out not to be downloadable (the Arena builds it with
`lake exe cache get`, which we never run). So version 0's second shelf is the Odd Ladder's
export: Lean 4.33.1, Lean core plus the ladder, 348 MB. Mathlib stays the plan for version 1.

**Contents:**
- the shelf records for `rh-alpoge@lean-4.33.1` and `odd-ladder@lean-4.33.1`;
- manifests for what already exists:
  - RH: the export (`5ea74b91…`), the index (`5a4ed377…`), the stage 3, 3b and 4 answers, the reductor measurement, the cut export, and the JOB 9 cuts;
  - the ladder: its export, its index, and the JOB 8 cuts;
- `tools/catalog.py` with `build`, `check` and `cairns`;
- `CATALOG.json`, `CATALOG.md`, and `cairns/Wesleystone88.md`.

**Expectations, written before building:**
1. `catalog.py check` on Timmy's PC prints no CORRUPT. Every item whose file is on the PC
   prints OK.
2. The RH items' fingerprints equal those already published in `results/` (`5ea74b91…` for
   the export, `5a4ed377…` for the index).
3. Running `catalog.py build` twice gives byte-identical `CATALOG.json` and `CATALOG.md`.
4. Every cut's `derived_from.piece` resolves to an export on the same shelf.
5. The cairn page for Wesleystone88 lists only stones with a check, and shows everything
   else as "waiting for a check". Today that is most things, and the page should say so
   honestly.
6. The full test suite still passes, and no published file has moved or changed.

## 8. Order of work

1. The cuts of JOBs 8 and 9 land.
2. Write `schema/shelf.json` and the `shelf` and `derived_from` additions to the manifest
   schema. Tests first: a good shelf, a slug clash, a cut pointing at another shelf's
   export (refused).
3. Write `tools/catalog.py` (`build`, `check`, `cairns`), standard library only.
4. Write the version 0 records, build, check, and compare with §7.
5. README: one line linking `CATALOG.md`.
6. Later, each as its own step: twins, sections (exact, through the dumper stone), imports
   from a first outside contributor, and the Pages view.

## 9. Open questions

- Slug format: `name@lean-<version>` is readable. Is it enough when two exports of the same
  shelf come from different exporter versions? Those are two **items**, not two shelves, so
  probably yes.
- Mathlib section size: by top folder (about 30 sections) or by second level (hundreds)?
- What counts as a "check" for a cut: both builders index it, a kernel accepts it, or both?
  Proposed: a kernel accepting it is LEAN-CONFIRMED for "this cut is a well-formed
  proof of the same statement". The builders agreeing is only well-formedness.
- How a contributor proves who they are beyond a pull request. Signed commits, later, if
  it ever matters.
