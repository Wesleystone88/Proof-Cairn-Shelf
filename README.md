# Proof Shelf

**A shared, checkable workshop for huge formal proofs. Bring your compute;
the shelf holds the pieces; Lean is the judge.**

| | |
|---|---|
| Idea dated | **2026-11-26** |
| Idea | Timothy Wesley Stone Underwood ([@Wesleystone88](https://github.com/Wesleystone88)) |
| Framework written by | Claude (Anthropic; Claude Opus 5.5), with Timothy Wesley Stone Underwood |
| Status | **Framework only.** Nothing is built yet. |
| License | MIT |

## The problem

Some formal proofs, like the Lean proof of the Riemann Hypothesis, are too big
for most people to build. Only those with very large machines can. Everyone
else works from a giant export file and writes their own one-off script for
every question. The answers end up scattered across repos and chat threads,
and nobody can tell which ones were checked.

## The idea

Build one shared **shelf**:

- **Everything is a piece**: build products, exports, indexes, questions,
  answers.
- **Every piece is named by its fingerprint** (SHA-256). It doesn't matter
  who holds a piece, because the piece proves what it is.
- **Anyone brings compute at their own size.** Big machines build; laptops
  run questions and check answers.
- **Nobody has to be trusted:**
  - *receipt answers* ("found it, here") are checked by pointing at the spot;
  - *absence answers* ("not found anywhere") are checked by two independent
    runs agreeing byte for byte;
  - anything that matters goes back to **Lean**, the only judge of truth.

```mermaid
flowchart TB
  A["Big machine<br/>runs the full build"] --> S
  B["Laptop<br/>runs scans and questions"] --> S
  C["Graph builder<br/>extracts who uses what"] --> S
  S["Shared shelf<br/>every piece named by its fingerprint"] --> L
  L["Lean re-checks<br/>nobody needs trusting"]
```

## Read the framework

**[FRAMEWORK.md](FRAMEWORK.md)** has the whole design:
- the principles;
- the kinds of pieces and the manifest format;
- the roles and the lifecycle;
- the verification levels (VOID / SINGLE-RUN / POINT-CHECKED / REPLICATED /
  LEAN-CONFIRMED / DISPUTED);
- the trust table;
- how work splits;
- storage and versions;
- the v0.1 experiment;
- the pre-registered falsifiers;
- the prior art.

## What's next (v0.1)

v0.1 is one small experiment, with no server:

1. Two people on two machines answer the same *absence* question about the RH
   kernel export, and check whether their canonical outputs have the
   **same SHA-256**.
2. A third person checks a *receipt* answer by reading only the lines the
   receipts point to, without scanning the whole export.

If both pass, the core bet holds and the next steps start. If not, the
falsifiers in FRAMEWORK.md §16 say what that means.

## Taking part

Open an issue if you:
- know of a system that already does this (falsifier F1: we would rather
  join it than rebuild it);
- have a machine and an afternoon and want to be Runner B in Experiment 1;
- have an independent tool that could answer the same question in a
  different way.

## Credit and AI use

The idea is Timothy Wesley Stone Underwood's. The framework text was drafted
by Claude, an AI model made by Anthropic, in conversation with him, and he
reviewed it. Claude is credited as co-author here and on the commits.
Copyright is held by Timothy, because an AI can't hold copyright under current
US Copyright Office practice.

Related work by the same author:
[My-RH-proof](https://github.com/Wesleystone88/My-RH-proof) and its
[export-audit](https://github.com/Wesleystone88/My-RH-proof/tree/main/tools/export-audit)
tool, which is meant to be the first tool on the shelf.
