> **Name:** this project is **Proof-Cairn-Shelf** (named 2026-11-26, the same day as the idea). The text below was written under the working name "Proof Shelf" and is kept as written. See Addendum 1 at the end.

# Proof Shelf: a shared, checkable workshop for huge formal proofs

**Framework, version 0.1 (idea stage, nothing built)**

| | |
|---|---|
| Idea dated | **2026-11-26** (Thursday, America/New_York) |
| Idea | Timothy Wesley Stone Underwood ([@Wesleystone88](https://github.com/Wesleystone88)) |
| Framework written by | Claude (Anthropic; model Claude Opus 5.5), with Timothy Wesley Stone Underwood |
| Status | Framework only. No code, no server, no shelf exists yet. |
| License | MIT (see `LICENSE`) |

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
