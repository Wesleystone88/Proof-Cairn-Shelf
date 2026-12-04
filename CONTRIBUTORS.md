# Contributors

Everyone who builds or checks this shelf. [STONES.md](STONES.md) says how a checked stone is laid.

## Stones

None laid yet under the current rule: a stone needs a check by someone other than the one who made the
piece. Yours could be the first.

## Meet the team

### Timothy Wesley Stone Underwood ([@Wesleystone88](https://github.com/Wesleystone88)), founder

Independent researcher, founder of [Noesis Lab](https://noesis-lab.com).

- Came up with Proof-Cairn-Shelf: a shared shelf of fingerprinted, checkable pieces of huge formal proofs,
  where anyone can bring their own compute.
- Makes every decision: what runs, what merges, what is published, and the rules themselves, including
  the stone rule.
- Runs the machines: every build, export and kernel check so far ran on his own computer.
- Reads the results and asks the questions that set each next night's work.

### The AI team

This project is built with AI, and says so. Every AI here works under Timmy's direction; none of them
decides what merges or what is published.

| Who | Made by | Where it works | What it does here |
|---|---|---|---|
| Claude in chat (Claude Opus 5.5 at present) | Anthropic | the Claude app | Plans each session and writes the prompts; drafts specs and pre-registrations; reviews results; researches the field; drafted the axiom footprint tool |
| Claude Code (Claude Sonnet 5.5 and Claude Opus 5.5) | Anthropic | Timmy's computer | Writes and tests the code; runs the builds, exports and kernel checks; keeps the logs; makes every commit and merge |
| Codex | OpenAI | Timmy's computer, in a folder of its own: it reads and writes there, with no builds and no git | Second reviewer: rounds of code review whose must-fix items Claude Code turns into failing tests before fixing them; hostile test files; the Proof Microscope page and its data contract; explainer pages; patch proposals |
| Dot (GPT), Noesis scout | OpenAI | outside the repository: it reads public sources and reports to Timmy | Finds and compares public sources; Claude Code reruns each claim with its own code before it enters a results file. That is not a stone: a stone needs a check by another person |

**How they work together.** Claude in chat plans, Claude Code builds and runs, Codex reviews, Claude Code
reproduces each finding as a failing test and then fixes it, and Timmy decides what merges. Each commit's
trailer records which Claude model wrote it.

## Built on

The [Lean](https://lean-lang.org) theorem prover and [Mathlib](https://github.com/leanprover-community/mathlib4);
lean4export, Lean's leanchecker and the nanoda kernel; Levent Alpöge's Lean proof of the Riemann
Hypothesis (with Claude), and Luke Sernau's shortened edition of it, which this shelf studies.
