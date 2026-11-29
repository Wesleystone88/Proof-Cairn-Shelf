# The Odd Ladder

Natural numbers built from nothing in plain Lean 4, with no Mathlib. Then 27 small facts climb, in 106 moves, to one bigger fact:

    (1 + 3 + 5 + ... the first n odd numbers) + n  =  2 x (0 + 1 + ... + n)

The goal is to watch every move Lean makes and follow the maths check by check.

## Files

| File | What it is |
|---|---|
| `Ladder.lean` | The ladder: 4 definitions and 27 theorems, with one move per line |
| `watch.py` | Runs Lean, captures the goal before every move, each proof term and its axioms, and writes `ladder-data.json` and `ladder-viewer.html` |
| `viewer_template.html` | The step-through page that `watch.py` fills in |

## Run it

From this folder, with any Lean 4 toolchain installed (no Mathlib, no `lake`):

    python watch.py

The script first checks `Ladder.lean` as written and stops on any error. It then writes `Ladder_watch.lean`, a copy with `trace_state` before every move, runs Lean on that copy, and builds the data file and the page from Lean's own messages.

Status: first run on 2026-11-28 with Lean 4.33.1. `Ladder.lean` checked cleanly as written, with no changes. All 106 moves were traced, all 27 proof terms were captured, and every theorem depends on no axioms. Two fixes to `watch.py` are described in `CHANGES.md`.

This PC has no default elan toolchain, so in PowerShell set one before running:

    $env:ELAN_TOOLCHAIN='leanprover/lean4:v4.33.1'
    python watch.py
