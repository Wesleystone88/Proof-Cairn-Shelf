# The cut export: only what `riemannHypothesis` reaches

2026-11-29. STAGE4.md §4, third question.

**This is a derived payload. No kernel checker has checked it.** It says nothing yet about
whether the cut is enough to re-check the theorem.

## The file

| | |
|---|---|
| File | `D:\rh-cut-export\riemannHypothesis-cut.ndjson` |
| SHA-256 | `307a7d8f930f6d4e89fbf4e20f014c1b3548826e96ab7da832f3bfd9cab19b03` |
| Size | 61,570,450,464 bytes |
| Derived from | export `5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e`, through index `5a4ed377…` |
| Made by | `tools/cut_export.py`, using the marks from `tools/reductor_sweep.py` |
| Time | 2,820 s to write; peak working set 10.9 GB |

| Lines | Original | Cut | Dropped |
|---|---|---|---|
| meta | 1 | 1 | 0 |
| names | 14,065,150 | 14,065,054 | 96 |
| levels | 21,604 | 21,604 | 0 |
| expressions | 1,065,214,335 | 1,065,212,063 | 2,272 |
| declarations | 1,468,418 | 1,468,390 | 28 |
| **all** | **1,080,769,508** | **1,080,767,112** | **2,396** |
| bytes | 61,570,595,788 | 61,570,450,464 | 145,324 |

## What it looks like

**It is simply the original export up to and including the line of `riemannHypothesis`.**
Everything reached comes before that line, and everything after it is not reached. So no id
had to be renumbered, and the file saves 145 KB out of 61.6 GB.

That was checked against the original itself, not only the index: the first 61,570,450,464
bytes of the stored export (each page checked against its fingerprint) have the SHA-256 above,
and the cut file read back from disk does too. Being a prefix of the original, it keeps the
original's dense ids and its "defined before used" order.

**So on this export the reductor's "never reached" cut saves nothing worth having.** Any real
reduction would have to come from what is reached but only carried along (FRAMEWORK.md
Addendum 3), or from separating library from the project's own declarations. Neither is
measured here.

## What is unknown

- **Whether a checker accepts it.** None was run, built or installed.
- **Kernel extras.** The RH repository's `export-targets.txt` asks for some constants by name,
  for checkers' sake. Three of them (`Nat.lor`, `Nat.xor`, `String.mk`, with `String.mk`'s one
  helper) are not reached by `riemannHypothesis` and are **not** in the cut. A checker that
  expects them may refuse it.
- **The other four theorems** in the RH repository's list are not in the cut, by design.
- "Reached" does not follow number or string literals to `Nat` or `String` (both are reached
  anyway).

## How the writer was tested

On the Odd Ladder export first: keeping everything reproduced it byte for byte; four real
cuts (which did renumber ids, dropping over 99% of lines) each indexed cleanly and, measured
again, had the same needed set with nothing unreached. Writer and tests are by the same
author (Claude).

`D:\rh-cut-export\marks\` (1.1 GB, one byte per expression and per declaration) is working
data and can be deleted.
