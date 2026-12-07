> **Name:** this project is **Proof-Cairn-Shelf** (named 2026-11-26, the same day as the idea). The text below was written under the working name "Proof Shelf" and is kept as written. See Addendum 1 at the end.
>
> **Current credit policy, 7 December 2026.** Early addenda use “stone” as a planned experiment name. Current human and AI credit is recorded separately in STONES.md and AI-CAIRN.md.

# Proof Shelf: a shared, checkable workshop for huge formal proofs

**Framework, version 0.1 (idea stage, nothing built)**

| | |
|---|---|
| Idea dated | **2026-11-26** (Thursday, America/New_York) |
| Idea | Timothy Wesley Stone Underwood ([@Wesleystone88](https://github.com/Wesleystone88)) |
| Framework written by | Claude (Anthropic; model Claude Opus 5.5), with Timothy Wesley Stone Underwood |
| Status | Framework only. No code, no server, no shelf exists yet. |
| License | Apache-2.0 from 2026-11-27 (see `LICENSE` and `NOTICE`); earlier versions MIT |

---

## 0. Record of origin

This idea came up on 2026-11-26 during work on the Lean formalization of the
Riemann Hypothesis proof (Alpöge), while answering one question: *why is
everyone writing their own scripts to ask questions about the same giant proof?*

**Who contributed what:**

- **Timothy Wesley Stone Underwood** put the problem and the core idea this way:
  only the big players can make big moves, because only they can build the
  whole proof. Instead, connect everyone into *one thing*. Bring your own
  compute. The *system* holds what everyone has done and separates it into
  pieces, like git in a cloud that everyone is taking apart together, so
  "who holds what" stops being a problem. If the next big proof is twice as
  long, this is how ordinary people still take part.
- **Claude** worked that idea into the framework below:
  - pieces named by fingerprint (§3, P1);
  - Lean as the only judge of truth (P2);
  - the split between *receipt answers* and *absence answers* (P4, §8);
  - the verification levels (§8) and the trust table (§9);
  - the three shapes of work splitting (§10);
  - the v0.1 experiment and its falsifiers (§14, §16).
- The receipt/absence split comes straight out of Timothy's own tool,
  [export-audit](https://github.com/Wesleystone88/My-RH-proof/tree/main/tools/export-audit).
  Its labels OPENED / MENTIONED / UNOPENED already separate claims that come
  with a location from claims that only an entire pass can back.

**AI use:** this document was drafted by an AI model (Claude) in conversation
with Timothy and reviewed by him. That is stated here on purpose. Copyright is
held by Timothy because, under current US Copyright Office practice, an AI
cannot hold copyright. Claude's part is recorded through this author credit
and through the co-author line on the commit.

**Honesty note:** we did a short search for existing systems on the day of the
idea (§15). Several systems already do *parts* of this. We did not find one
that does the whole thing, but the search was not exhaustive. If it already
exists, the right move is to join it, not to rebuild it (falsifier F1, §16).

---

## 1. The problem

### The picture

Picture a giant cathedral that was built once, by one crew, with a crane
almost nobody else owns. Everyone else wants to inspect it: which beams carry
weight, which are decoration, which doors lead nowhere. But the only way in is
to rebuild the cathedral yourself, or to work from photocopies of the
blueprints that someone made once.

So each inspector photocopies the same blueprints again, writes their own
measuring tool, measures one thing, and leaves. Nobody's measurements are kept
in one place. Nobody checks anyone else's measurements unless they repeat the
whole job.

### The real version (the RH Lean proof, November 2026)

- The proof is too large for most people to build. Only people with very
  large machines can run the full build.
- What ordinary people *can* get is the kernel export (a dump of every
  declaration in Lean's lowest-level form):
  - about 7.7 GB compressed and 61.5 GB unpacked;
  - about 1.08 billion lines;
  - 1,468,418 declarations.
- Within days, at least four separate efforts started asking questions of the
  same proof, each from scratch:
  - a Python script for the import cone;
  - a trace of a trimmed version;
  - a full-export field scan (export-audit);
  - a public request for a plain list of declaration names.
- A single pass over the export takes hours on a home PC. Every new question
  means another pass, or another one-off script.
- Answers live in personal repos, chat threads and screenshots. There is no
  shared place that says:
  - this question was asked;
  - this is the answer;
  - this is how sure we are;
  - this is who checked it.
- Work on the same proof already spans several Lean versions (for example
  v4.33.1 and v4.35.0), so pieces made by different people do not always fit
  together.

### The gap, stated exactly

> There is no shared, open place where many people, each with whatever
> compute they have, can add pieces of work on one huge formal proof, where
> each piece and each answer is named, traceable and checkable, and where
> nobody has to trust anybody, only Lean.

Parts of this exist (§15). The combination does not, as far as we found.

---

## 2. The idea in one paragraph

Build a **shelf**. Everything anyone produces is a **piece** on the shelf: a
build product, an export, an index, a question or an answer. Each piece is
named by its **fingerprint**, so it does not matter who holds it or where it
is stored, because the piece proves what it is. Anyone can **bring their
compute** and add pieces. Nobody has to be trusted, because:

1. **receipt answers** ("it is *here*") are checked by pointing at the spot;
2. **absence answers** ("it is *nowhere*") are checked by two or more
   independent runs agreeing;
3. anything that really matters is sent back to **Lean**, the only judge of
   truth.

```mermaid
flowchart TB
  A["Big machine<br/>runs the full build"] --> S
  B["Laptop<br/>runs scans and questions"] --> S
  C["Graph builder<br/>extracts who uses what"] --> S
  S["Shared shelf<br/>every piece named by its fingerprint"] --> L
  L["Lean re-checks<br/>nobody needs trusting"]
```

---

## 3. The four pictures behind it

These four analogies are the whole design. Everything after this section is
detail.

### Picture 1: the fingerprint (content addressing)

A seed packet whose barcode is printed *from the seeds inside it*. Two packets
with the same seeds have the same barcode. Swap one seed and the barcode
changes. You never need to ask "whose packet is this?"; you read the barcode.

*Standard term:* a cryptographic hash (here SHA-256) used as the name of the
content. This is called content addressing. Git, Lean's build tool Lake, and
Bazel already work this way inside their own systems.

### Picture 2: the tower (dependency order)

A proof is a tower. Floor 30 cannot be built until floors 1–29 exist. If one
crew builds floors 1–29 and puts them on the shelf, everyone else starts at
floor 30. Nobody rebuilds the ground floor again.

*Standard term:* the module dependency graph (a DAG). Built modules (`.olean`
files) are cached and shared.

### Picture 3: the Sudoku (checking is cheaper than doing)

Solving a Sudoku is hard. Checking a filled-in grid is easy. So you can let a
stranger do the hard part, as long as the result can be checked cheaply.

*Standard term:* verification is cheaper than search. For proofs, Lean's kernel
is the checker.

### Picture 4: the receipt (two kinds of answers)

If someone says "the spare key is under the third flowerpot," you check one
flowerpot. If someone says "there is no spare key anywhere on this property,"
you can't check that by looking in one spot. You have to search the whole
property, or have a second person search it independently and see whether
they agree.

*Standard terms:*
- a **witness** or **certificate**, for positive (existential) claims;
- **replication** (redundant computation with a quorum), for negative
  (universal) claims.

---

## 4. Principles

These are the rules every part of the design has to follow. They are numbered
so later sections can point to them.

**P1. Pieces are named by fingerprint.** Every piece's name is the SHA-256 of
its exact bytes. A piece refers to the pieces it was made from by their
fingerprints. So the whole shelf is one big graph of fingerprints, like git's
object graph.

**P2. Lean is the only judge of truth.** The shelf stores, organizes and
labels. It never decides whether mathematics is true. Anything claimed as
mathematically true must end in something Lean (or an independent Lean kernel)
checks.

**P3. No contributor needs to be trusted.** Every answer must be checkable by
someone else: by pointing (receipts), by replication (absence) or by Lean.
Credit goes to people; *trust* goes only to checks.

**P4. Every answer declares its kind.** An answer is either a **receipt
answer** (it lists where it found something) or an **absence answer** (it says
something was not found anywhere). The two kinds are verified differently
(§8). An answer that does not declare its kind cannot rise above SINGLE-RUN.

**P5. Every question is pre-registered, with controls.** Before anyone runs a
question, the question, the exact command, the expected-result rule and the
controls are posted and fingerprinted. There are two kinds of control:
- a **positive control** is something the run *must* find;
- a **negative control** is something it *must not* find.

If a control fails, the answer is VOID, whatever else it says.

**P6. Every piece records where it came from.** That means:
- who made it;
- with what tool, and which version of the tool;
- from which input pieces;
- on which Lean version;
- on what date.

Nothing is anonymous by default. Credit is automatic.

**P7. Versions never mix silently.** Every piece is tied to an exact Lean
toolchain and an exact source commit. Pieces from different versions live on
different shelves, and the fingerprints make any mixing visible.

**P8. Bring compute at your size.** Work is cut so that a laptop can do a
useful part. Big jobs (full builds, the first full index) are separate pieces
that big machines can take on.

**P9. Nothing is deleted. Things are only superseded.** Wrong answers stay on
the shelf, marked VOID or DISPUTED, with the reason. This is the history of
the work, the same way git keeps history.

**P10. Labels come with plain definitions.** Every label in an answer has a
one-line plain-language meaning attached, so readers cannot take it to mean the
opposite of what it says.

**P11. Answers are canonical.** An answer's output is written in a fixed,
sorted form with no timestamps, file paths or machine names. That way two
honest runs of the same question produce *the same bytes*, and so the same
fingerprint. Without this, replication cannot be checked by comparing
fingerprints.

---

## 5. The pieces

Every piece has a small **manifest** (a JSON file of a few kilobytes) and,
for big pieces, a **payload** (the big file itself). The shelf proper holds
only manifests. Payloads live on mirrors (§11).

### 5.1 Piece kinds

| Kind | What it is | Example | Typical size |
|---|---|---|---|
| `source` | An exact source snapshot | repo URL and commit hash, plus the toolchain | tiny |
| `build-artifact` | One built module (`.olean` and friends) | one floor of the tower | KB–GB |
| `export` | A kernel export (lean4export format) | the RH `solution.ndjson.zst` | GBs |
| `index` | A derived lookup table built from an export, made once and queried many times | name table; per-declaration "mentions" in statement vs proof; field openings | varies |
| `tool` | A pinned analysis tool | export-audit v2, identified by its file's fingerprint | KB |
| `question` | A pre-registered question (P5) | "Is field `OAt.geo` opened anywhere outside these two declarations?" | tiny |
| `answer` | One run's answer to one question | the canonical output and its receipts | KB–MB |
| `check` | Someone checking an answer: a point-check, a replication or a Lean confirmation | "receipts 1–7 checked, all match" | tiny |
| `dispute` | A recorded disagreement | two runs gave different fingerprints | tiny |

### 5.2 Manifest sketch (not final)

```json
{
  "shelf": "proof-shelf/0.1",
  "kind": "answer",
  "sha256": "<fingerprint of the canonical payload>",
  "size_bytes": 18234,
  "inputs": {
    "export":   "sha256:<fingerprint of the export>",
    "tool":     "sha256:<fingerprint of export_audit.py>",
    "question": "sha256:<fingerprint of the question manifest>"
  },
  "toolchain": "leanprover/lean4:v4.33.1",
  "source": { "repo": "https://github.com/<owner>/<repo>", "commit": "<hash>" },
  "answer_kind": "absence",
  "result": "UNOPENED",
  "label_meanings": {
    "UNOPENED": "No declaration in this export takes this field out of the structure."
  },
  "controls": [
    { "expect": "OAt.lam=OPENED", "passed": true },
    { "expect": "fixture.c=UNOPENED", "passed": true }
  ],
  "receipts": [],
  "made_by": "github:<handle>",
  "made_on": "2026-11-26",
  "machine_note": "free text, never part of the fingerprint",
  "mirrors": ["https://...", "D:/rh-data/..."],
  "level": "SINGLE-RUN"
}
```

For a **receipt answer**, `receipts` lists each place found:

```json
{ "decl": "<full declaration name>", "export_line": "<line number in the export>",
  "line_sha256": "<fingerprint of that one export line>",
  "how": "re-wrapped" }
```

A checker who has the same export (same fingerprint) can jump to that line
and confirm it without scanning the rest of the file.

### 5.3 What "the same piece" means

Two pieces are the same if and only if their fingerprints match. There is no
other notion of sameness on the shelf. Two exports of "the same proof" made
with different tool versions are *different pieces*, and the shelf says so
openly.

---

## 6. Roles

Anyone can take any role, and one person can take several. The shelf records
who did what (P6).

| Role | Brings | Produces |
|---|---|---|
| **Builder** | A big machine | `build-artifact` pieces (tower floors) and `export` pieces |
| **Indexer** | A medium machine, one long pass | `index` pieces |
| **Asker** | A question | A pre-registered `question` piece |
| **Runner** | Any machine | `answer` pieces |
| **Point-checker** | A laptop | `check` pieces for receipt answers |
| **Replicator** | Any machine, ideally a different one from the first runner | A second `answer` to the same question; agreement becomes a `check` |
| **Lean confirmer** | Lean, plus the parts of the build the claim needs | `check` pieces at LEAN-CONFIRMED level (§8) |
| **Tool author** | Code | `tool` pieces, with fixtures and controls |
| **Mirror** | Disk space | Keeps payloads available (§11) |
| **Curator** | Time | Keeps the shelf tidy, merges manifests, flags duplicates. Curators judge *format* only, never truth (P2). |

---

## 7. How work flows (the lifecycle)

1. **Pin the source.** Someone posts a `source` piece: the repo, the commit
   and the toolchain. Every later piece points back to it.
2. **Build the tower (big machines).** Builders build modules and post
   `build-artifact` pieces. Others download floors instead of rebuilding
   them. Where two builders build the same module, their fingerprints are
   compared (see open question Q1 on reproducible builds).
3. **Export.** A builder runs lean4export and posts the `export` piece. Its
   fingerprint becomes the anchor for every analysis question.
4. **Index once.** An indexer makes one long pass and posts `index` pieces.
   For example:
   - the name table;
   - for each declaration, which constants its *statement* mentions and
     which its *proof* mentions;
   - for each structure field, where it is opened.

   A second indexer replicates this, and the index is not used for
   REPLICATED answers until two indexers agree.
5. **Ask.** An asker posts a pre-registered `question`, with its command,
   controls and pass rule (P5).
6. **Run.** Runners post `answer` pieces. With an index, most questions take
   seconds or minutes instead of hours.
7. **Check.**
   - Receipt answers: point-checkers confirm the receipts (cheap).
   - Absence answers: replicators run the question independently. If the
     canonical fingerprints match and the controls pass, the answer is
     REPLICATED.
8. **Confirm in Lean (when it matters).** A claim that will be used to argue
   about the mathematics goes back to Lean. Examples:
   - a theorem statement checked by the kernel;
   - a removal patch that is built to see whether the proof still goes
     through;
   - a re-check with Comparator or an independent kernel.

   Only then is it LEAN-CONFIRMED.
9. **Dispute when needed.** If runs disagree, a `dispute` piece is posted.
   Both answers stay visible. A third run, a different tool or a Lean check
   settles it, and the losing answer is marked, not deleted (P9).

---

## 8. Answer kinds and verification levels

### 8.1 The two kinds

| Kind | Says | Examples (from the RH work) | Cheap check? |
|---|---|---|---|
| **Receipt** | "Found it, here." | "Field `OAt.lam` is OPENED in declaration D." "Name N is mentioned by declarations D1, D2." | **Yes**: look at each receipt. |
| **Absence** | "Not found anywhere." | "Field F is UNOPENED." "`ch_top` never reaches `hExpl6`." "Nothing outside these two declarations opens `OAt.geo`." | **No**: needs a whole pass, so use replication. |

Some answers are *mixed*: "opened only in D1 and D2" is a receipt for D1 and
D2 plus an absence claim for everything else. Mixed answers are checked both
ways, and their level is the *lower* of the two.

### 8.2 Levels

| Level | Meaning in plain words | How a piece gets there |
|---|---|---|
| **VOID** | A control failed. The answer says nothing. | Any control failed (P5). |
| **SINGLE-RUN** | One run, controls passed, nobody has checked it yet. | Default for a new answer. |
| **POINT-CHECKED** | Someone else looked at every receipt and each one is where the answer says. | Receipt answers only. |
| **REPLICATED** | At least two independent runs gave byte-identical canonical output, and all controls passed. | Absence answers (and the absence part of mixed answers). Stronger if the runs used different machines, and stronger again if one used a *different tool*. |
| **LEAN-CONFIRMED** | Lean (or an independent Lean kernel) checked a statement that captures the claim. | Lean confirmers. |
| **DISPUTED** | Runs disagree. Both results are shown. | Automatic on mismatch. |

A level always says *what* was checked. "REPLICATED" means "two runs agree on
this export with this tool". It does **not** mean "true about the
mathematics". Only LEAN-CONFIRMED says something about the mathematics, and
only about the exact statement Lean checked.

---

## 9. Trust: what can go wrong, and what catches it

| What goes wrong | Example | What catches it |
|---|---|---|
| A lazy or fake run | Someone posts "UNOPENED" without scanning | The positive control can't be faked without running; replication |
| A tool bug | The scanner misses an unusual expression shape | Positive and negative controls; fixtures with known answers; a second, independent tool |
| The wrong input | The run used a different export than claimed | Inputs are named by fingerprint; anyone can recompute it |
| A tampered big file | A modified export or `.olean` | Fingerprint mismatch. Final checks treat these files as hostile input, as Comparator does |
| Mixed versions | Pieces from v4.33 and v4.35 combined | Pieces are tied to their toolchain (P7); the fingerprints differ |
| Collusion | Two people fake a matching replication | Anyone can add a third run; a different-tool replication; nothing is deleted (P9) |
| A misread label | A reader takes a label to mean the opposite | Plain definitions attached to every label (P10) |
| A stale answer | An answer about an old commit is used for a new one | Answers are bound to their input fingerprints |
| An over-claimed answer | "Two scans agree" presented as "the math is settled" | Levels say exactly what was checked (§8.2) |

---

## 10. Splitting the work: three shapes

Different jobs split in different ways. Knowing which shape a job has tells
you how many people can help at once.

### Shape A: many independent questions (the ETP shape)

Like the Equational Theories Project (§15): millions of small questions that
don't depend on each other. Hand them out and collect the answers. This is the
easiest shape.

### Shape B: the tower (builds)

Modules depend on their imports. The **work frontier** is the set of modules
whose imports are all already on the shelf. Builders take modules from the
frontier. Each built module raises the frontier. A contributor still needs
the floors below on disk, but downloads them instead of building them.

### Shape C: one long stream (the export)

The export is one long file where later lines point back to earlier ones (a
line uses the numbers of expressions defined above it). So you **cannot**
simply cut it into chunks and hand them out: chunk 7 would need everything
defined in chunks 1–6.

The way around it is to **index once**:
- One long pass, done once and replicated once, turns the stream into
  per-declaration records: name, kind, what the statement mentions, what the
  proof mentions, and which fields it opens.
- After that, each record stands alone, and questions split by declaration
  into Shape A.

The first pass is the price of entry; it is paid once, not once per question.

---

## 11. Storage: who holds what

- **The shelf holds only manifests.** These are small text files that can
  live in an ordinary git repository and be reviewed like code.
- **Big payloads live on mirrors**: personal drives, Zenodo, Hugging Face,
  university storage. A manifest lists every mirror known to hold its
  payload.
- **Fetch by fingerprint.** Anyone can fetch a payload from *any* mirror and
  check it by recomputing the fingerprint. It no longer matters who holds the
  file, which is the "who holds what" problem solved at the level of names.
- **A piece stays alive while at least one mirror holds it.** Pieces that
  matter (exports, replicated indexes) should have three or more mirrors.
- **Cost is the real limit.** One RH export is 61.5 GB unpacked. Build
  products are larger. The framework moves the question from "who holds
  this?" to "who pays to keep a copy?", and does not answer that second
  question (open question Q4).

---

## 12. Versions

- The shelf is really **one shelf per (source commit, toolchain) pair**.
- A question can be re-asked on a new version. The new answer is a new piece
  that points to the old one with "same question, new version".
- Answers are **never** carried across versions automatically. A field that
  is UNOPENED on one version says nothing about the next.

---

## 13. Credit and openness

- Everything on the shelf is public.
- Every piece names who made it (P6). Tool authors are credited through the
  `tool` pieces. Answers credit the tool they used.
- AI use is stated on every piece where an AI did part of the work.
- The shelf **never posts anywhere on anyone's behalf.** Community spaces have
  their own rules (for example, the Lean community asks that LLMs not be used
  to write comments on its GitHub and Zulip), and people speak for
  themselves there.

---

## 14. Version 0.1: the smallest real test

v0.1 tests the central bet with no server and no new infrastructure:

> Can two strangers, each on their own machine, produce a **byte-identical**
> answer to an absence question about a huge proof? And can a third person
> check a receipt answer **without** a full pass?

### What v0.1 contains

- This repository, holding:
  - `FRAMEWORK.md` (this file);
  - `manifests/`: JSON manifests only;
  - `schema/`: the manifest format, written as JSON Schema;
  - `tools/shelf_check.py`: a small script that recomputes a payload's
    fingerprint, compares two answer manifests, and prints MATCH,
    MISMATCH or VOID.
- One `export` piece: the RH kernel export, named by its SHA-256, with its
  known mirrors.
- One `tool` piece: export-audit, with a new `--canonical` output mode (P11).

### Experiment 1: absence answer, replication

- **Question:** one absence question about the RH export, pre-registered with
  its controls (for example: which fields of a named structure are UNOPENED).
- **Runner A:** Timothy, on his machine.
- **Runner B:** a second person on a different machine, using the same export
  fingerprint and the same tool fingerprint.
- **PASS:** both canonical outputs have the same SHA-256, and every control
  passes on both runs.
- **FAIL:** the fingerprints differ. Find the cause before anything else is
  built.

### Experiment 2: receipt answer, point-check

- **Question:** a receipt question (for example: in which declarations is
  field `OAt.lam` opened?).
- **Checker:** a third person who gets only the receipts: the declaration,
  the export line number and that line's fingerprint.
- **PASS:** every receipt checks out by reading only those lines (no full
  pass), and the checker records how long it took.
- **FAIL:** any receipt doesn't match, or a check needs a full pass.

### Experiment 3 (optional): different tool

The same question as Experiment 1, answered by a *different* implementation,
for example a short independent script written from the export format
specification. If it agrees, Experiment 1's answer becomes REPLICATED with
different tools.

### Not in v0.1

- servers;
- shared builds;
- automatic indexing;
- any user interface.

These come only if v0.1 passes.

---

## 15. Prior art: what already exists

Short search on 2026-11-26. Not exhaustive.

| System | What it already does | What it doesn't do (for this purpose) |
|---|---|---|
| **Git** | Content-addressed objects and history inside one repository | No notion of a checked *answer*; whoever hosts the repo holds it |
| **Lake caches (Lean's build tool)** | Caches build artifacts indexed by content hashes, local and remote; a Reservoir cache service; S3-style services need buckets | Covers build products, not analysis answers or their verification levels. We could not confirm whether it would host something the size of the RH proof |
| **Mathlib cache** | Mathlib built once and downloaded by everyone | Started as a Mathlib-only feature (Lake's newer caches generalize it); the tower picture, done for one library |
| **Bazel remote cache / remote execution** | Action cache plus a content-addressable store (SHA-256), with remote execution farms | Designed for trusted build farms, not for untrusted volunteers or proof analysis |
| **BOINC (volunteer computing)** | Replication-based validation: a job runs on two unrelated computers, results are accepted if they agree, and a quorum is used otherwise | General computing; no Lean judge, no receipt/absence split |
| **Equational Theories Project** (Tao et al.) | Crowdsourced math with machine help: 22,028,942 implications settled, all validated in Lean, coordinated with Zulip, GitHub, CI and a blueprint | Worked because the problem split into independent pieces (Shape A). It was not built for one giant proof (Shapes B and C) |
| **Comparator, lean4export, nanoda and other independent kernels** | A trustworthy judge for Lean proofs; treats `.olean` and `.lean` files as hostile input; independent kernels re-check exports | The judge in our picture, not the shelf |
| **Loogle, LeanSearch, LeanExplore** | Search over Mathlib declarations; Loogle can pre-compute an index for Mathlib | Search tools for libraries people *can* build; not contributor-built or verification-levelled |
| **Dependency-graph datasets** (MathlibGraph; TheoremGraph with LeanGraph) | "Index once, query fast": a Mathlib snapshot with 308,129 declarations and 8.4M edges; TheoremGraph with 388,105 Lean declaration nodes and 11.3M typed edges across 25 projects, with an API and an MCP server | Snapshots built by one group. Not open for untrusted contributors to add pieces and answers with verification levels |
| **Pantograph, LeanInteract, LeanDojo** | Python driving a running Lean | Need Lean running with the project loaded, which is impossible for most people on a proof this size |
| **export-audit** (Underwood) | A one-pass scanner of a kernel export with OPENED / MENTIONED / UNOPENED labels, positive and negative controls, and a self-test | One tool, one person. It is meant to become the first `tool` piece on the shelf |

### What appears to be missing

As far as we found, nothing combines all three of these:
1. **untrusted contributors** adding pieces and answers;
2. answers that carry their **kind** (receipt or absence) and a
   **verification level**;
3. a design aimed at proofs **too big for most people to build**.

Proof Shelf is that combination.

---

## 16. Falsifiers: what would show this is wrong or unnecessary

These are pre-registered. If any of them turns out true, we say so in this
file.

- **F1: It already exists.** If an existing system already lets untrusted
  contributors add checkable pieces and answers for an arbitrary huge Lean
  proof, then Proof Shelf is unnecessary, and the right move is to contribute
  there.
- **F2: Replication can't be made exact.** If two honest runs of the same
  question cannot be made to produce byte-identical canonical output
  (Experiment 1 fails, and the cause is something we can't remove), then
  absence answers need a different check, such as a validator that compares
  meaning instead of bytes, the way BOINC allows.
- **F3: The export is too low-level.** If the questions people actually ask
  can't be answered from the kernel export (for example because they depend
  on source-level structure the export erases), then the shelf needs pieces
  that only builders can make, and "bring your laptop" covers less than
  hoped.
- **F4: Nobody can afford to hold the payloads.** If no one but the original
  builder can keep the large files available, the commons fails on cost,
  whatever the design.
- **F5: Questions don't repeat.** If almost every question is asked only once,
  building an index once never pays for itself. Then a good single-pass tool
  is enough, and the shelf adds bookkeeping, not speed.

---

## 17. Open questions

- **Q1. Reproducible builds.** Do two machines building the same Lean module
  from the same source and toolchain produce byte-identical `.olean` files?
  If not, build pieces need a different sameness check (for example,
  comparing exports instead of `.olean` files).
- **Q2. A canonical index format.** What exact shape should the first index
  have, so that two independent indexers produce identical bytes?
- **Q3. Choosing replicators.** How should replicators be chosen so that a
  coordinated fake is hard? Random assignment? Requiring a different tool?
- **Q4. Who pays for the shelf?** Mirrors, funding, institutions? (F4.)
- **Q5. Elaborator-level data.** How do we bring in richer data that only
  builders can extract (typed dependency edges, source positions) without
  making laptop contributors second-class?
- **Q6. Credit format.** How should contribution credit be shown so that
  runners and checkers get recognized, not only builders?
- **Q7. Where should it live?** Is this best as its own project, or as a
  proposal to the people who maintain Lake, Reservoir, Comparator or an
  existing graph dataset?

---

## 18. Glossary: plain word → standard term

| Plain word used here | Standard term |
|---|---|
| fingerprint | cryptographic hash (SHA-256); content address |
| shelf | content-addressed store, plus a manifest registry |
| piece | object / artifact |
| tower, floors | module dependency DAG; build artifacts |
| receipt | witness / certificate for an existential claim |
| absence answer | universal negative claim |
| replication | redundant computation; quorum validation |
| point-check | certificate verification |
| index once | precomputation / materialized index |
| work frontier | the ready set in a topological build order |
| control | positive / negative control; known-answer test |
| canonical output | deterministic serialization |

---

## Sources

- Equational Theories Project final report: <https://arxiv.org/abs/2512.07087>
- Lean reference manual, Lake (caches, Reservoir and S3 cache services): <https://lean-lang.org/doc/reference/4.37.0-rc1/Build-Tools-and-Distribution/Lake/>
- Zulip thread on Mathlib-specific cache vs Reservoir cloud builds: <https://leanprover-community.github.io/archive/stream/270676-lean4/topic/What.20projects.20are.20eligible.20for.20cache.3F.html>
- BOINC: A Platform for Volunteer Computing (result validation): <https://arxiv.org/abs/1903.01699>
- Bazel remote caching (action cache and CAS): <https://bazel.build/remote/caching>
- Comparator: <https://github.com/leanprover/comparator>
- Loogle: <https://github.com/nomeata/loogle>
- LeanExplore: <https://arxiv.org/abs/2506.11085>
- The Network Structure of Mathlib (MathlibGraph): <https://arxiv.org/abs/2604.24797>
- TheoremGraph: <https://arxiv.org/abs/2606.25363>
- export-audit: <https://github.com/Wesleystone88/My-RH-proof/tree/main/tools/export-audit>

---

## Addendum 1 (2026-11-26, later the same day)

Written by Claude after the local MVP was built. Apart from the name note at the top, the sections above are unchanged.

### Name

**Proof-Cairn-Shelf**, chosen by Timothy Wesley Stone Underwood.
- A cairn is a pile of stones built by many travelers, one stone each. Nobody owns it, and
  it marks the way for the next person.
- The shelf is where the pieces are held.

Code identifiers and fixture labels keep the working name `proof-shelf`, because they are
part of existing pieces' fingerprints (P1).

### Prior art found after §15 was written

| System | What it did | Difference |
|---|---|---|
| **Barnraising** (MIT PDOS, early 2000s) | Cooperative web caching; its SSL-splitting work served data securely from untrusted caches | The same worry about untrusted holders, but for web content, not proofs or verification levels |
| **Project Bayanihan** (MIT, 1998) | Volunteer computing over the web, named for community cooperation like barn raising | General computing; no Lean judge, no receipt/absence split |

Sources:
- <https://pdos.csail.mit.edu/archive/barnraising>
- <https://groups.csail.mit.edu/cag/bayanihan/>

### Corrections learned from building the local MVP

These come from MVP.md's revision notes, R1–R14.

- **§5.2 mixes two things in the answer manifest.** It puts the canonical result next to
  run details (`made_by`, `made_on`, `machine_note`) and stores a `level`. In the built
  version:
  - an **answer** record holds only the canonical result and its receipts;
  - who ran it, where and when goes in a separate **run** record;
  - levels are **worked out from the records, never stored** (MVP R9, R10).
- **Receipts give a byte offset and length.** Line numbers are kept for people to read, but
  finding line N needs a scan from the start (MVP R1).
- **P1 gains page fingerprints.** A large payload is stored as fixed-size pages plus a page
  table, and the page table's hash is the payload's identity. A checker verifies only the
  pages it reads: two receipts in a 50,000-line file read 2 of 159 pages (MVP R2).
- **§14's script name changed.** It names the helper script `tools/shelf_check.py`; the
  built tool is `tools/shelf.py` (MVP R14).

### Status at the time of this addendum

- **Tests:** local MVP stage 1 passes all 24 tests on three machines: cloud Linux, a Linux
  VM and native Windows.
- **Cross-machine answer:** the S2 absence answer matched byte for byte on all three.
  That is labelled cross-machine, same operator, not REPLICATED.
- **Still outstanding from §14:** a second person's run, and the real RH export.

---

## Addendum 2 (2026-11-26, night): two decisions by Timothy

Recorded by Claude at Timothy's request; the decisions and their reasons are his. The
sections above are unchanged.

### Decision 1: REPLICATED needs a different tool AND an outsider

Timothy, answering "who checks the checkers?": *"it needs verification. So it should be
both a different tool an a outsider verifying."*

Each half closes a different hole:
- **A different tool** catches a bug that two honest runs of the same program would share.
- **An outsider** catches one person faking both runs.

Contributor names are claims the shelf can't prove, so the round is also run **blind**:
1. The outsider gets the question, never the first answer.
2. Each side publishes a **salted commitment** to its answer's value hash before seeing
   the other's. The salt stops anyone guessing a small answer, like "opened nowhere", by
   hashing the few possibilities.
3. Both sides reveal, and the commitments are checked.

So §8.2's REPLICATED now means:
- at least two runs with byte-identical canonical answers;
- passing controls;
- made by **different people** using **different tools**;
- with each side **committed blind** before the reveal.

Anything less stays labelled as what it is: SINGLE-RUN, MATCH (same operator), or
cross-tool MATCH (same operator, different tool). The stage-3 tools implement this:
`tools/shelf_stream.py` (`commit`, `verify-commit`), `tools/serious_test.py` (the blind
pass) and OUTSIDER.md.

### Decision 2: the crowd already exists; the shelf gives it somewhere to land

Timothy, on why anyone would bring compute: *"why is everyone bringing compute now? We
all jump on rh with ai an alot did not even knowing ai at all."*

Motivation is not the missing piece. When the RH formalization appeared, many people
turned up within days, many of them using AI for the first time, and all of them already
spending their own compute. What's missing is a place for that work to land:
- Today it scatters into one-off scripts, screenshots, PDFs and threads, and nobody can
  tell what was checked.
- On the shelf, each contribution is a stone in the cairn, with the contributor's name on
  it and an honest label for how well it has been checked.
- A newcomer's first run counts too, as SINGLE-RUN, until an outsider with another tool
  backs it up.

The labels do the sorting, so nobody has to be kept out.

### Stage 3, built the same night (see STAGE3.md)

The shelf now works at full size:
- a packed store and one-pass ingest from `.zst`;
- many questions in one streaming pass;
- breadcrumb receipts that cover structures and recursor rules;
- a second "no id twice" tool;
- an adapter for comparing against export-audit;
- the serious-test script with its pre-registered real-export questions
  (`questions/stage3-rh.json`).

The first real-export run is the next step.

---

## Addendum 3 (2026-11-27, morning): the reductor and the translator, two ideas by Timothy

Recorded by Claude at Timothy's request. The ideas and the quoted words are his, dated
27 November 2026. The sections above are unchanged.

### The reductor (planned as stage 4)

Timothy: *"a reductor... since everything gets mapped... keeps track of the stuff that could
be bumped from it... As we tag an mark we could keep track of a reduced version."*

**The picture.** Start at the headline theorem and trace backwards: what it uses, what those
use, and so on, like tracing a family tree from the youngest generation back. Anything the
trace never reaches can be cut, and what's left is the reduced proof.

**How it works on the shelf:**

1. **One backward sweep.** If every id is defined before it is used, which stage 3b checks
   on the real export, then walking the file from the end towards the start finds every
   ancestor in a single pass.
2. **Two kinds of "not needed":**
   - **Never reached.** This is dead code, and it can be cut.
   - **Reached but only carried along.** Examples are hypotheses taken and never used, or
     fields never opened. These can't simply be deleted, because other pieces still point
     at them. The reductor **tags** them, and removing them means rewriting proofs.
3. **The cut proves itself.** The reduced payload goes on the shelf as a new payload,
   recorded as *derived from* the original by a named tool. An independent kernel checker
   then re-checks it. If the reduced payload still checks, states the same theorem and uses
   the same axioms, the reduction is proven safe. The receipt is the kernel itself.
4. **Repeat.** Timothy: *"searched it, cut... searched again found more reductions."*
   - Cutting what is never reached is exact, so it is finished in one pass.
   - Further rounds come from the tags: someone rewrites the source, the project is rebuilt
     and exported again, and the export is reduced and re-checked.
   - Each round is a stone on the cairn: how big the proof still is, with receipts.
5. **Separate the library from the proof's own pieces.** Mathlib and Lean's core are reached,
   but they are trusted library. The list that matters to a human reader is the project's
   **own** declarations that are still reached.

**First measurement.** Of the export's 1,468,418 declarations, how many are reachable from
the headline theorem, and how many of those are the project's own? Part of what can be cut
may already be missing from the export: if it was exported from the theorem's dependencies
only, the savings are in the source repository instead.

### The translator (later, and a bigger tool)

Timothy: *"a bigger tool idea though is something that translate this line of lean here
means 3x2= 6"*. The goal is *"a very finite list of lines... that we can translate the lean
from."*

- **Meaning lives in a declaration, not a line.** One line of the export is one node of an
  expression tree ("apply this to that"), so on its own it means very little. The
  translator works one declaration at a time, on the reduced list. It goes from Lean's own
  printed statement, to standard maths notation, to plain words.
- **Translations are answers like any other, so they get labels.**
  - A machine draft is SINGLE-RUN.
  - A person who checks it against the Lean statement raises its label.
  - Two translations that disagree are DISPUTED.
  - A translation is never called verified just because the Lean is.
- **What it serves.** The readable core of a huge proof, which is what mathematicians want
  out of the formal one.

### The checked sidecar (added the same day, late morning)

Timothy, on where translation belongs: *"mathlib is where the real translation should be...
something that keeps the exact translation/equation everything meaningful an load bearing
to carry along side."*

**How a library like Mathlib carries meaning today:**
- names (`Nat.add_comm` reads as "adding natural numbers commutes");
- written descriptions (docstrings) and the headers at the top of each file;
- notation;
- a documentation website;
- lists that map textbook theorems to their Lean names.

All of it is hand-written, and **Lean checks none of it**. A description can be wrong or go
out of date without anything noticing.

**The idea.** Every declaration gets a **sidecar** that travels *beside* the library, not
inside it, holding:

| Field | What it holds |
|---|---|
| translation | maths notation and plain words, definitions first |
| conventions | what the statement leans on, e.g. whole numbers only, x/0 = 0, Mathlib's value for ζ(1) |
| load-bearing | which hypotheses and fields the proof actually uses (what export-audit and pass-through audits measure) |
| examples | concrete cases checked by the kernel |
| round trip | the English written back into Lean and proven equivalent, where possible |
| label | DRAFT, EXAMPLES CHECKED, ROUND-TRIP CHECKED, REVIEWED or REFUTED |
| pin | the **statement fingerprint** and the library commit |

**The pin is what makes it "exact".** The statement fingerprint is the SHA-256 of the
statement's tree with names written out, not export line numbers. If the statement ever
changes, the fingerprint changes, and the translation turns **stale by itself**. Load-bearing
information is about the proof, so it would be pinned to the proof as well.
`samples/translator/fingerprint.py` computes it, and two checks were run on 27 November:
- the same statement gives the same fingerprint from two different exports;
- changing the statement changes the fingerprint.

**Size.** Timothy expects the sidecar could double or triple the data. That's fine, because
it lives alongside and doesn't bloat the library. Start with definitions, since meaning flows
from them, and with famous theorems.

**Sample 0** (`samples/translator/sample0-two-plus-three/`): 2 + 3 = 5 built from nothing.
- It shows how the checker works it out, one bead at a time.
- It uses no axioms at all, and a wrong claim is rejected.
- Its export is 419 lines and 16 declarations, half of them machinery Lean generates.
- It includes one sidecar entry filled in by hand.

**Status.** An idea, part of the translator. It comes after stage 3b, the blind round and a
second, non-RH proof.

---

## Addendum 4 (2026-11-27, morning): "Mathematics Before Verification", an idea by Timothy (written up with GPT)

Recorded by Claude at Timothy's request. The idea is Timothy's. Its write-up
(*Mathematics Before Verification*, research draft version 0.1, 27 November 2026) and the
prototype were written by **Timothy with GPT**. They are filed unchanged in
`samples/proof-engine/`. Timothy's framing: *"its a
idea... im not saying this is right or exact but what if.."* **Status: an idea. Nothing has
been built on it yet.**

### The idea in one picture

The translator (Addendum 3) runs **backwards**: it starts from finished Lean and works out
what it means. This idea runs **forwards**: you write the maths step by step, and each step
carries its own Lean check ticket. The readable proof and the Lean come out of **one shared
record** at the same time, so nothing has to be translated afterwards. The two are halves
of one bridge: backwards for giant existing proofs such as RH, forwards for new ones.

From the write-up: a proof node is Pᵢ = (Γᵢ, Sᵢ, Rᵢ, Dᵢ, Cᵢ). That is a context, a
statement, a rule, the earlier steps it depends on, and a certificate or "pending". Each
node's obligation is Γᵢ, {Sⱼ : j ∈ Dᵢ} ⊢ Sᵢ, checked by Lean. *"An AI may propose a
transformation, but it cannot insert a certified result merely by producing plausible
code."*

### How it fits the shelf

- **It's the shelf's own kind of record.** A node is a statement, a rule (tool), its
  dependencies (hashes) and a status. The status stays pending until a checker accepts it,
  and failed obligations stay visible and can't be built on. The shelf already works this
  way, so it could be where such records live, with the same labels.
- **It enforces hidden conventions while the proof is built.** The prototype refuses "cancel
  a" unless "a ≠ 0" is on the record (with a = 0, x = 2, y = 7 as the counterexample).
  Translator sample 1 had to *discover* conventions like that afterwards: whole numbers
  only, 0! = 1, 1 is not prime.
- **It has a ready-made first benchmark.** The write-up's list includes "prove infinitude
  of primes", and translator sample 1 (`samples/translator/`) is exactly that, written by
  hand. Can the engine produce the same record and Lean?

### What was checked on 27 November

- `python demo.py` reproduces the prototype's `Generated.lean` and `proof.md` byte for byte,
  and rejects the cancellation that has no assumption, as the write-up says. The run was
  on Python 3 with SymPy 1.14.0.
- The generated Lean has **not** been compiled. It needs Mathlib, which wasn't available.

### The hard parts (honest)

1. **Algebra is the easy zone.** "Subtract b from both sides" is a rewrite. "Take a prime
   factor of n! + 1" is a whole theorem, with a "there exists" and a choice inside it.
   Quantifiers, induction and limits are where a registry of rules could grow until it is
   re-inventing Lean's tactics. The real test is whether the record stays readable at
   Euclid's level, not at a + b = c.
2. **Semantic alignment** (the write-up's own §12). SymPy and Lean disagree at the edges.
   SymPy simplifies x/x to 1 without asking; Lean defines x/0 = 0, so x/x = 1 only when
   x ≠ 0. The typed record has to be in charge, not SymPy. The round-trip check from
   translator sample 1 (write the claim back into Lean and have the kernel prove it
   equivalent) is one concrete tool.
3. **Prior art to compare against before claiming novelty** (the write-up's §11 asks for
   this too):
   - **Lean Blueprint:** human-written LaTeX linked to Lean declarations, with a
     dependency graph coloured by formalization status; big formalization projects use it.
   - **Isabelle/Isar:** readable structured proofs.
   - **Naproche:** checks proofs written in controlled natural language.
   - **Verbose Lean:** near-English Lean for teaching.

   The candidate new part is the combination: one typed record that generates both sides,
   a certificate per step, and AI proposals held as pending.

### When

After stage 3b and the blind round, so it doesn't pull focus from the shelf. The first
step would be to compile the generated Lean against a pinned Mathlib. The second would be
Euclid as benchmark #1.

---

## Addendum 5 (2026-11-27, morning): Intake, the shelf's front door, an idea by Timothy

Recorded by Claude at Timothy's request. The idea is Timothy's: *"so many people make these
different lean pieces we should make a layer like Intake that allows bridging pieces into
the shelf."* **Status: an idea. Nothing has been built on it yet**, except the one adapter
noted below.

### Why

People aren't going to rewrite their tools for the shelf. In a single week of RH work the
outside pieces included:
- Sutherland's export and its published hashes;
- export-audit's field scans;
- meta-codex's `#audit_*` reports;
- a red team's hundreds of receipts;
- checker reports from leanchecker and lean4lean.

"Bring your compute" only works if the shelf takes that work **as it already is**.

### The picture

A loading dock. Every package gets scanned, labelled with where it came from, and sorted
before it goes on the shelf. Nothing gets opened up and repacked, and nothing gets trusted
just because it arrived.

### What Intake does with each piece

1. **Fingerprint it and record where it came from:** who made it, the link, the commit or
   release.
2. **Pin what it's about:** which proof (export hash or source commit), and which Lean and
   Mathlib versions. Pieces about different versions are never compared as if they were the
   same thing. The red team's "4.35.0 rejection" was exactly that kind of mix-up: a Lean
   release quirk, not the RH proof.
3. **Convert it with an adapter**, one per format, into the shelf's canonical answer shape.
   The adapter is named and fingerprinted like any other tool. The first adapter already
   exists: `tools/adapters/export_audit_result.py` (stage 3).
4. **Keep the original bytes untouched** beside the converted answer, so anyone can check
   that the adapter didn't change anything.
5. **Label it IMPORTED.** Someone claims this, and the shelf hasn't checked it. **Intake
   never raises trust.** Only the shelf's own checks do: re-runs, breadcrumb receipts and
   the blind round (Addendum 2).

A sketch of one intake record:

| Field | Example |
|---|---|
| source | who, link, commit or release |
| original | sha256 of the bytes as received |
| about | export sha256 or source commit; Lean and Mathlib pins |
| adapter | name and sha256 of the converter used |
| definition | what this tool means by its words, e.g. "opened = `proj` or accessor; `rec`/`casesOn` not counted" |
| answer | sha256 of the converted canonical answer |
| label | IMPORTED, until a shelf check says more |

### The hard part: definitions, not formats

Different tools use the same word for different things. For "opened", export-audit doesn't
count `rec`/`casesOn` and meta-codex does. So every adapter has to record the tool's
**definition** along with its numbers. Otherwise two answers look like they disagree when
they're really answering different questions. When the definitions match and the answers
still differ, the shelf shows it honestly as DISPUTED.

### When

Alongside the first blind round. If Jacky is the outsider, his meta-codex output needs
exactly this: a second adapter, with its definition written down before the reveal. Intake
gets built for a real use, not as a separate project.

---

## Addendum 6 (2026-11-30, early morning): three gaps after "yes, it checks", written by Claude at Timothy's request

Written by Claude (Anthropic; Claude Opus 5.5). Timothy asked: *"reflect on the build so far
an think about lean an proof overall an think of 3 really core ideas that the lean community
needs an then think about how we can fill them gaps"*. The three ideas below are Claude's
answer. **Status: three ideas, each with a first stone. The plans and expectations in this
addendum were written before any of those stones was run, and are not to be edited after.**
Two measurements made earlier the same night already point the same way (see the end).

### Why look past the checkers

Whether a proof is valid is well covered. The Lean Kernel Arena tests 36 checker entries,
Lean 4.35 ships `lake comparator` and `leanchecker --from-export`, and the RH export has been
accepted by several independent kernels ([Sutherland](https://math.mit.edu/~drew/grh/)). The
shelf does not compete there. What is thin is everything that comes **after** the checkers
say yes.

### Gap 1: a map of a giant proof

**Picture.** The kernel can tell you every street in the city is paved. Nobody has drawn the
highways.

**Evidence.**
- Kevin Buzzard on the RH proof: nobody yet knows why the theorem is true
  ([Al Jazeera](https://www.aljazeera.com/news/2026/11/21/riemann-hypothesis-has-the-worlds-most-famous-maths-problem-been-cracked)).
- There is no built-in theorem-level dependency command, "as far as I know"
  ([Zulip, December 2025](https://leanprover-community.github.io/archive/stream/239415-metaprogramming-/-tactics/topic/Theorem-level.20dependency.20graph.html)).
- 74.2% of the dependency links in Mathlib are made by Lean's elaborator, not written by a
  person ([mathlib-network](https://arxiv.org/html/2604.24797v2)).

**What the shelf adds: the spine.** Take the graph the path finder walks: one node per
declaration line (an inductive block is one node), and an edge wherever one node uses
another. A node *d* **dominates** a node *n* when every route from the top to *n* passes
through *d*. The nodes *d* dominates are its **region**: everything in the proof that exists
only to serve *d*. Drawn as a tree (the *dominator tree*, a standard graph method), this is
the proof's spine: the few lemmas that whole regions of the proof hang from.

**Stone 1a: the ladder's spine.** Compute the spine of `odd_meets_gauss` on the ladder
index. **Check by brute force.** For every node *d*, delete *d*, redo the walk from the top,
and collect the nodes that are no longer reached. That set must equal *d*'s region, for every
node, with no exceptions.

**Stone 1b: the RH spine.** Compute the spine of `riemannHypothesis` on the reference index
(`5a4ed377…`). Record:
- the top's immediate children in the spine;
- the 20 largest regions, with size and share of the 1,468,389 reachable declarations;
- the spine's depth;
- the same list again with helper names folded into their parents, as on the
  `readable-routes` branch.

**Check** the three largest regions by brute-force deletion (one full walk each).
**Expectations:** no numbers are predicted. The regions of the top's children must not
overlap. Their sizes, each counting the child itself, must add up to exactly 1,468,389,
because every reachable declaration hangs under exactly one of them. Every brute-force check
must match. A mismatch is reported as a bug, not explained away.

**Honest limit.** Domination is about the dependency graph, not about ideas. The largest
regions may turn out to be infrastructure, such as the complex numbers, rather than the deep
lemmas. That would be a result too, and the folded list is there to help tell the two apart.

### Gap 2: the fine print

**Picture.** A contract. The kernel checks every signature, but somebody has to read the
clauses. If a definition means something slightly different from what you think, a perfect
proof proves the wrong thing.

**Evidence.**
- Sutherland: the results depend on Mathlib's definitions meaning what they are meant to
  mean ([Sutherland](https://math.mit.edu/~drew/grh/)).
- Comparator's own README says definition "holes" need human review
  ([comparator](https://github.com/leanprover/comparator/blob/master/README.md)).
- The Deicyde mirror notes that comparator cannot detect a modified Mathlib
  ([Deicyde](https://github.com/Deicyde/riemann-hypothesis)).
- AxiomMath's conditional ERH proof rests on whether three of its own definitions match three
  published papers ([erh-totally-real](https://github.com/AxiomMath/erh-totally-real)).

**What the shelf adds.**
- **A reading list:** the definitions you must read to trust what a theorem *says*.
- **A fingerprint of that list,** so anyone can confirm the fine print has not changed.
- **Clause watching across versions.**

**Already measured (not yet reviewed, same author):** the reading list of `riemannHypothesis`
holds 2,448 declarations, against 1,468,390 for the whole proof (branch `reading-list`).

**Stone 2a: two fingerprints for a reading list.**
- A **shelf-local** fingerprint: SHA-256 over the export lines of the listed declarations,
  in export order, together with every line they point to.
- A **portable** fingerprint: each declaration written out in a name-resolved form, so file
  ids are replaced by what they stand for. Each declaration's form is hashed, then the sorted
  list of those hashes is hashed.

**Check:** renumber the ladder export's ids, without changing its meaning. The portable
fingerprint of the ladder's reading list must stay identical. The shelf-local one may change.

**Stone 2b: clause watch** (waits for the Mathlib 4.36.0 shelf). The top is Mathlib's own
`RiemannHypothesis` definition, which exists on both shelves. Compute its reading list on
both, and compare declaration by declaration using portable fingerprints. Each one comes out
**same**, **changed**, or **on one side only**. No counts are predicted. A changed entry is
shown in both forms and never called an error: Mathlib changes how definitions are written,
and a changed form does not by itself mean a changed meaning.

**Later: stone 2c.** The reading list of each axiom statement in a conditional proof, such
as AxiomMath's three. It needs that project's export.

**Honest limit.** A reading list says what to read. It does not say whether those
definitions are right.

### Gap 3: a commons for checking work, with credit

**Picture.** A barn raising. One farmer can't lift the frame, but twenty neighbours can, and
everybody remembers who came.

**Evidence.**
- Checking this one proof took 48 hours and 82.6 GiB of memory on Lean's default kernel, 72
  hours on the paranoid kernel, and 122 hours and 45 minutes in `lake comparator`
  ([Sutherland](https://math.mit.edu/~drew/grh/)).
- "Dozens of people" reproduced the export
  ([Lean FRO and Mathlib Initiative](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)),
  but their results are scattered across web pages and chat.
- The nearest thing to credit is the Arena's citable rounds.

As AI writes proofs faster than people can check or explain them, checking and explaining
become the scarce work. That work has no shared ledger and no credit.

**What the shelf adds.** Everything already built:
- fingerprints and levels (§8.2);
- blind replication (OUTSIDER.md);
- stones and cairns (STONES.md);
- the catalogue of shelves (STAGE5.md).

Later, it adds splitting big checks into pieces that ordinary machines can carry.

**Stone 3a: cited checks.** Enter the checks Sutherland's page reports as `check` records
with the method "reported at <URL>, not re-run by the shelf". **Expectation:** they show in
the catalogue as *cited*. They count as nobody's stone, and they never raise a level on their
own.

**Stone 3b: the first outside stone.** Two targets are ready for anyone to re-run on their
own machine:
- the ladder fingerprint (`de446933…`);
- the five-theorem count (1,484,729), redone with their own builder or their own walk.

**Later: stone 3c.** Splitting a kernel check into pieces needs a checker that can check one
slice, given trusted earlier slices. Research that first.

### What already points this way (measured 30 November, by the same author)

- **The five-theorem count held.** The path finder, run from all five headline theorems,
  reaches 1,484,729 constants. That is the number Rubinstein published for "the declarations
  the theorems depend on", using different tools. The prediction was written down first, but
  it was not blind: the 28 unreached lines were already known (`results/stage4-five-roots.md`).
- **The reading list exists:** 2,448 declarations.
- **Rehearsal on outside files.** Both builders agree on all 237 Lean Kernel Arena tests.
  Two tests the Arena calls valid are refused by the pcs-index/1 format (sparse or
  out-of-order ids). That is a known format limit, to be decided.

### Risks

- These three needs are read from the public record. Lean people have not confirmed them.
  The only test is whether anyone uses what we build.
- Every result so far has one author. Outside stones come first.
- None of this is a verdict on any proof's mathematics, and it never competes with the
  checkers.

### Order

1. Stones 1a and 2a: small, and both on the ladder.
2. Stone 1b: one large run on the RH index.
3. Stone 3a, together with STAGE5.md version 0.
4. Stone 2b, once the Mathlib shelf exists.
