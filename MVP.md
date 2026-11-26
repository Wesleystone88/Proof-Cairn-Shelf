<!-- Credit header added 2026-11-26; the spec text below it is unchanged. -->
| | |
|---|---|
| Project | Proof-Cairn-Shelf (working name when this spec was written: Proof Shelf) |
| Spec written by | Timothy Wesley Stone Underwood, with GPT (OpenAI) |
| Date | 2026-11-26 |
| Revision 1 | Claude (Anthropic; Claude Opus 5.5), 2026-11-26: see "Revision notes" at the end. The original text is kept as written. |
| Built and tested | stage 1, 2026-11-26: `results/mvp-results.md` |

# Proof Shelf — Local MVP specification

**Status:** proposed, ready for implementation review; not tested or pinned.
**Relationship to FRAMEWORK.md v0.1:** a small-sample prerequisite, not a replacement for the RH experiments in §14. Preserve the original framework and attribution. No new framework version is assigned here.

## 1. Objective

Demonstrate that independently produced research can be preserved, checked, exchanged and reused without repeating unnecessary work. Test the mechanics on tiny samples before attempting the large Lean export.

## 2. Foundation

One storage primitive: an immutable finite byte sequence (piece). Its address is SHA-256 of exact bytes. A hash is a practical identifier, not proof of mathematical truth. Reject a conflicting payload at an existing address; never silently overwrite it.

A research act is an occurrence in the world; the Shelf stores a record claiming that occurrence happened. An operation definition, question, answer, evidence and verification record are all pieces. Distinct occurrences have distinct occurrence identifiers, even when their answer bytes agree. A reference does not guarantee availability.

Research view: pieces → acts → pieces. Storage view: pieces with typed references. Roles and positions distinguish ordered or repeated inputs. Content cycles are permitted in the projected research graph; known causal dependencies between occurrences must be acyclic. Unknown provenance stays unknown.

```mermaid
flowchart TD
  P[Immutable bytes] --> H[SHA-256 identity]
  H --> R[Typed references]
  R --> Q[Question and controls]
  R --> A[Occurrence record]
  Q --> A
  A --> O[Canonical answer and evidence]
  O --> V[Scoped verification record]
  V --> S[Derived shelf view]
  O --> U[Reuse in new investigation]
  U --> A
```

The arrows describe conceptual dependencies, not a requirement that hash references form cycles. Store completed records after their referenced outputs; never require a record to contain its own hash.

## 3. Proposed record contract

Raw payloads may be arbitrary bytes. Structured records use UTF-8 JSON, sorted object keys, compact separators, no BOM or trailing newline, integers only for numeric fields, no duplicate keys, no NaN. Arrays preserve order. Use Python's json.dumps with sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False for this restricted MVP; this is not a claim of general cross-language canonical JSON. Hash the serialized bytes, not the filename. Every structured record has `schema: 1` and `kind`. All hash references are lowercase 64-character hexadecimal SHA-256 strings. The following fields are required unless explicitly nullable.

| Kind | Fields beyond schema and kind |
|---|---|
| manifest | payload hash, media type, contributor, date, source context, producing run reference (nullable), input references |
| question | scope/input references, operation/tool reference, exact command and parameters, answer kind (receipt/absence/mixed), expected-result rule, positive and negative control definitions, context |
| answer | question reference, canonical result, receipts where applicable; no run IDs, timestamps, machine names or local paths |
| run | occurrence UUID, question reference, tool reference, ordered inputs, ordered outputs, contributor, machine label, UTC date, context, status, control results |
| check | occurrence UUID, target references, checker/tool reference, contributor, UTC date, method, scope, outcome, evidence references, context |

An input/output entry contains `role`, `position` (nonnegative integer), `piece` (hash). Input entries may additionally contain `source` (prior run-record hash and output position/role) or null. Validate source against the prior run's output and matching piece. Do not infer source from matching hashes. A manifest is separate from its payload so identical bytes can have multiple provenance records. Run records do not reference manifests that reference those same runs. Provenance for externally introduced payloads is recorded separately; do not invent a producing run.

Context records exact source revision and tool version; Lean version is null with explicit `not_applicable` for arithmetic fixtures, and mandatory for Lean work. Different contexts cannot silently be compared as the same experiment. UUIDs distinguish records, not prove independent execution. Contributor and machine labels are claims, not authentication.

## 4. Four core operations

- **Preserve:** write bytes under their hash, idempotently; validate existing bytes before accepting duplicate.
- **Retrieve:** return exact bytes or explicit MISSING/CORRUPT outcome.
- **Relate:** preserve typed records and validate schema, reference roles, source links and context; missing references remain unresolved.
- **Check:** verify payload integrity or a declared claim with a scoped checker; preserve the check record separately.

Use a local directory of content-addressed objects, JSON Schema for structured records, and a small Python CLI. Suggested commands: `put`, `get`, `validate`, `compare`, `check`, `exchange`. These are proposed interface names, not existing commands. Exchange copies objects by hash and verifies each on arrival; it need not copy every dependency. Never execute imported tools automatically.

## 5. Small-sample experiments (pre-registered)

### S1 — Reuse

Dataset D = [1,2,3,4,5,6,7,8,9,10]. Filter even integers to E = [2,4,6,8,10]. Positive control: 2 must be included; negative control: 3 must not be included. Independent completeness checker compares E to the full expected list. Two subsequent acts consume E only: count = 5, sum = 30. Record their actual input reads; neither may read D or rerun filtering. These aggregates are derived sample outputs, not a new formal-proof answer kind or a Lean-confirmed claim.

### S2 — Receipt and absence

Fixed UTF-8 fixture with LF endings, including final LF:

```text
alpha
beta
alpha
gamma
```

Receipt question: locate exact lines equal to alpha. Expected 1-based lines 1 and 3, each with SHA-256 of exact line bytes including LF. Positive control beta at line 2; negative control delta absent. Checker receives a trusted fixture reference and reads only receipt locations after fixture identity has been established; record reads and elapsed time. Point checks establish reported locations, not completeness. Completeness is a separate absence component if claimed.

Absence question: delta occurs nowhere as an exact line. Expected canonical result: absent. Positive control alpha present; negative control zeta absent. Run twice with distinct occurrence IDs, same fixture/tool/question/context and passing controls. Compare canonical answer bytes. Simulated runs on one machine demonstrate comparison mechanics only, not independent replication. Record a later real two-machine run separately.

### S3 — Fault injection

Publish incomplete E = [2,4,6,8]; controls still pass, completeness check rejects. Count = 4 and sum = 20 are correct relative to incomplete E but not D's even subset. Preserve both branches and the scoped rejection. Also test failed controls, interrupted runs, corrupted bytes, unavailable dependencies, conflicting answers and unverified provenance.

## 6. Verification semantics (preserve FRAMEWORK.md P1–P11)

| Label | Meaning |
|---|---|
| VOID | A required control failed; no usable answer from that run |
| SINGLE-RUN | One completed run with passing controls |
| POINT-CHECKED | All reported receipts checked by another checker; not a completeness claim |
| REPLICATED | At least two genuinely independent runs, identical canonical answers, passing controls and matching context |
| DISPUTED | Comparable eligible runs disagree or a scoped check rejects a claim; retain evidence |
| LEAN-CONFIRMED | Exact mathematical statement checked by Lean or independent Lean kernel; unavailable in arithmetic-only MVP |

Mixed claims require both receipt and absence checks. Unknown independence must not be promoted to REPLICATED. MATCH means bytes agree, not that independence or correctness is established. Missing or corrupt dependencies block affected checks; an interrupted run cannot qualify as successful. Derive status from immutable records; do not overwrite answer bytes. Keep integrity, execution eligibility, and claim assessments separately visible rather than treating these labels as a single total ordering.

## 7. Acceptance tests

| ID | Test | Pass condition |
|---|---|---|
| T01 | Duplicate bytes | Same hash, one payload |
| T02 | One-byte change | Different hash for fixed sample |
| T03 | Retrieve | Exact bytes; corruption detected |
| T04 | Repeat execution | Distinct run records, same canonical answer |
| T05 | Ordered/repeated inputs | 7−3=4, 3−7=−4, 3+3=6; roles preserved |
| T06 | Conflicting answers | Both retained, disagreement visible |
| T07 | Incorrect result | S3 completeness check rejects despite passing controls |
| T08 | Recursive check | New check references prior check without mutation |
| T09 | Reuse | Count and sum read E only; no repeat filter |
| T10 | Missing reference | Explicit unresolved status; no promotion |
| T11 | Unchanged output | Same content hash, valid projected content cycle |
| T12 | Interrupted execution | No eligible successful answer |
| T13 | False provenance | Unverified claim cannot establish independence; mismatched source rejected |
| T14 | Two local shelves | Exchange preserves hashes and records |
| T15 | Repeated import | Idempotent, no duplicate payloads |
| T16 | Failed controls | VOID even if answer matches another run |
| T17 | Receipt scope | S2 locations checked without rescanning after identity establishment; no completeness promotion |
| T18 | Absence comparison | S2 canonical bytes match; simulated runs not labeled REPLICATED |
| T19 | Context mismatch | Comparison refused as equivalent experiment |
| T20 | Causal links | Known source matches output; impossible causal cycles rejected |

All tests must run from a clean temporary directory, without network or Lean. Record actual results, expected results, commands, tool version and failures. Do not silently alter fixtures or expected outcomes after seeing results; document revisions and rerun.

## 8. Build order and boundaries

1. Freeze fixture bytes and record schemas.
2. Implement preserve/retrieve and integrity tests.
3. Implement record validation and typed references.
4. Implement sample operations, canonical answers and scoped checks.
5. Implement local exchange and derived status view.
6. Execute all acceptance tests and record failures, limitations and measured reuse.
7. Review and pin the local MVP only after acceptance; then proceed to FRAMEWORK.md §14 using export-audit fixtures before the full RH export.

Suggested repository additions: `MVP.md`, `schema/`, `tools/shelf_check.py`, `fixtures/mvp/`, `tests/`, `results/`. Inspect existing files first; do not overwrite unrelated work. No servers, databases, UI, automatic indexing, AI agents, accounts, reputation or distributed scheduling. No changes to export-audit or RH proof repository are authorized by this specification alone.

## 9. Exit criteria and limitations

Local MVP passes only when all 20 tests pass and the results ledger is reviewable. This does not establish scale, security against malicious contributors, genuine independence, cheap receipt access on compressed exports, or mathematical truth. The original v0.1 requires real independent RH runs and third-party receipt checks; those remain outstanding. A failure must identify the smallest necessary revision rather than trigger feature expansion.

## 10. Handoff instruction

Implement only this local MVP. Read FRAMEWORK.md first. Treat the record contract and CLI names as proposed design decisions; flag contradictions before changing them. Use standard-library Python where practical, document any dependency, preserve exact bytes, and report test commands and results. Do not claim tests passed unless executed. Do not push or pin a version without review.

---

## Revision notes (revision 1, 2026-11-26, by Claude)

Written while building and testing stage 1. The spec above is unchanged; these notes
say where the build differs and why. Each one is open to review.

**R1. Receipts point at bytes, not line numbers.** To find line N you have to read
lines 1 to N−1, which is a full scan on a big file. Receipts now carry a byte `offset` and
`length` plus the line's sha256. `line_no` is kept for people to read but is never used to
check anything. (T17.)

**R2. Page fingerprints (a sixth record kind, `pages`).** Checking one receipt should not
require hashing the whole file. A large payload is stored as fixed-size pages plus a page
table (`page_size`, `length`, the list of page hashes). The page table's hash is the payload's
identity: it commits to every page, so a checker verifies only the pages it reads. Result
on the 50,000-line fixture: two receipts checked by reading **2 of 159 pages**. (T17, X03.)

**R3. "Reads E only" is enforced by the runner, not just declared.** Each operation runs
in a fresh, empty folder holding only the tool and the inputs the question names. T09 also
records exactly which bytes were handed to `count` and `sum`. Scope: this keeps honest tools
honest. It is not a sandbox against a malicious tool.

**R4. T20's cycle test cannot fail, so it was reworded.** References are hashes of finished
records, and a record cannot contain its own hash. So a causal loop cannot be built in the
first place. T20 now checks that a valid source link verifies, that a link to an unknown run
is UNRESOLVED, and that a record trying to cite itself ends up citing something else.

**R5. REPLICATED is unreachable in this MVP, by design.** Contributor and machine labels are
claims. `compare` reports MATCH or MISMATCH and lists independence facts separately (same
contributor claimed? same machine label claimed? same OS?) with `verified: false`.

**R6. Bytes are exact on every OS.** Every file is written in binary mode with explicit
UTF-8, and `.gitattributes` (`* -text`) stops git from changing line endings on Windows.

**R7. `lean_version` is the string `"not_applicable"`** for arithmetic and text fixtures.
This settles "null with explicit not_applicable".

**R8. Added answer kind `derived`** for S1's count and sum. This labels them as derived
sample outputs, as the spec asks, without calling them receipt or absence claims.

**R9. Field-level changes.**
- Questions carry `operation` and `params` as well as `command`.
- In run records, `status` is `completed` or `interrupted`, and a `note` field was added.
- A run's outputs are the answer record (position 0) and the raw value (position 1).
- `position` is the index in the list, for inputs and outputs alike.
- Check records add `reads` (pages or bytes read, time) and `details`.
- All records are strict: unknown or missing fields are errors.

**R10. Status is three separate things.**
- **Execution, per run:** ELIGIBLE, VOID, INTERRUPTED, BLOCKED or PROVENANCE-REJECTED.
- **Claim, per answer:** SINGLE-RUN, POINT-CHECKED, POINT-CHECKED + COMPLETENESS-CHECKED or
  DISPUTED.
- **Upstream:** worked out from declared sources only, never from matching hashes.

**R11. Tools are executed only if trusted.** The runner runs a tool only if its hash equals
the local `tools/shelf_ops.py`, or is passed explicitly. Exchange never executes anything. (X02.)

**R12. Fixture added: `s2-big.txt`.** It is regenerated by `fixtures/mvp/make_big.py`, and
its sha256 is frozen in `FIXTURES.sha256`. It shows that the cost of a receipt check does not
grow with file size.

**R13. Two tests use constructed records.** T06 (conflicting answers) and T16 (failed
control) store hand-made run records. The same question, tool and inputs cannot honestly give
two different answers or a different control result in this deterministic MVP. These records
stand in for "someone reported this".

**R14. CLI names.** The commands are `put`, `get`, `validate`, `run`, `check-receipts`,
`compare`, `status`, `exchange` and `demo-s2`. The spec's single `check` became
`check-receipts` for now. Completeness and integrity checks are library functions so far.

### Status against section 9 (exit criteria)

- **Tests:** all 20 acceptance tests and 4 extra checks pass, and the ledger is in
  `results/mvp-results.md`.
- **Failure log:** the first run failed one test (T10), and `results/mvp-history.md` records
  the cause and the fix.
- **Second machine:** the suite also passed 24 of 24 on a second machine
  (`results/mvp-results-pc.md`).
- **Cross-machine match:** the S2 absence answer matched byte for byte across both machines
  (`results/cross-machine-s2.md`). That is labelled cross-machine, same operator, not
  REPLICATED.

Per section 8, step 7, this is **not pinned** until it is reviewed. Still outstanding:
- a native Windows run;
- a run by a second person;
- the RH experiments in FRAMEWORK.md §14.
