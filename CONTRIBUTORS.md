# Contributors

Everyone who builds or checks this shelf. [STONES.md](STONES.md) says how a checked stone is laid.

## Stones

**Human stones: 0 · AI stones: 14** (14 December 2026).

The human roll is open for its first independently checked contribution. See [the AI cairn](AI-CAIRN.md) for the separate AI records.

## Meet the team

### Timothy Wesley Stone Underwood ([@Wesleystone88](https://github.com/Wesleystone88)), founder

Independent researcher, founder of [Noesis Lab](https://noesis-lab.com).

- Came up with Proof-Cairn-Shelf: a shared shelf of fingerprinted, checkable pieces of huge formal proofs,
  where anyone can bring their own compute.
- Makes every decision: what runs, what merges, what is published, and the rules themselves, including
  the stone rule.
- Supplies and operates the project computer. Run reports name the checker where recorded. Machine receipts give the command, timing and machine details.
- Reads the results and asks the questions that set each next night's work.

### The AI team

This project is built with AI, and says so. Every AI here works under Timmy's direction; none of them
decides what merges or what is published.

| Who | Made by | Where it works | What it does here |
|---|---|---|---|
| Claude in chat (Claude Opus 5.5 at present) | Anthropic | the Claude app | Plans each session and writes the prompts; drafts specs and pre-registrations; reviews results; researches the field; drafted the axiom footprint tool |
| Claude Code (Claude Sonnet 5.5 and Claude Opus 5.5) | Anthropic | Timmy's computer | Writes and tests the code; runs the builds, exports and kernel checks; keeps the logs; makes every commit and merge |
| Codex | OpenAI | Timmy's computer, in a folder of its own: it reads and writes there, with no builds and no git | Second reviewer: rounds of code review whose must-fix items Claude Code turns into failing tests before fixing them; hostile test files; the Proof Microscope page and its data contract; explainer pages; patch proposals |
| Dot (GPT), Noesis scout | OpenAI | outside the repository, reading public sources | Reports source comparisons to Timmy. Claude Code’s receipts identify the claims it reran. The AI cairn lists qualifying comparisons and candidates. |

**How they work together.** Claude in chat plans, Claude Code builds and runs, Codex reads and reviews, and Timmy decides what merges. Claude Code’s reports name the review controls it reproduced. Each commit’s trailer records which Claude model wrote it.

## Built on

The [Lean](https://lean-lang.org) theorem prover and [Mathlib](https://github.com/leanprover-community/mathlib4);
lean4export, Lean's leanchecker and the nanoda kernel; Levent Alpöge's Lean proof of the Riemann
Hypothesis (with Claude), and Luke Sernau's shortened edition of it, which this shelf studies.
