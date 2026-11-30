# Overnight batch, 2026-11-29

Times are local. Committed on 2026-11-30 as a record; at the time of the batch nothing below
except the pre-registration was committed.

## Final status (22:52): batch finished

| Job | Result |
|---|---|
| 1. Reductor's first measurement | **Done. Expectation held** (axioms exactly `propext`, `Classical.choice`, `Quot.sound`). All but 28 of 1,468,418 declarations are reached. |
| 2. Test suite on main | **7 suites pass, 1 fails** (`test_idea_stamp.py`; the test is at fault, not fixed). |
| 3. Stone 1 on Linux | **Skipped**: no WSL distribution installed. |
| 4. Cut export | **Done.** It is just the original up to `riemannHypothesis`'s line (145 KB smaller). |

**For you to decide** (details below):
1. The idea-stamp test needs its own empty ledger.
2. `results/stage4-reductor-first.json` is 136 MB, too big to commit to GitHub as it is.
3. Whether to commit the results and the two new tools (`tools/reductor_sweep.py`,
   `tools/cut_export.py`). Only the pre-registration is committed.
4. `D:\rh-cut-export\` holds 61.6 GB, which is nearly a second copy of the export.


## Set-up

- 21:03 Keep-awake process started (a Python process calling `SetThreadExecutionState`; no
  power setting changed). It also notes C: free space once a minute.
- C: 71.5 GB free, D: 203 GB free, laptop on mains power.

## Job 1: the reductor's first measurement

- 21:04 Pre-registration `results/stage4-reductor-prereg.md` committed and pushed (`1a626b9`).
- 21:05 `path_find.py` run started on the reference index.
- 21:26 `path_find.py` finished (1,285 s, peak working set 10.6 GB).
- 21:27 Backward sweep started; 21:44 finished (1,047 s). 21:45 results written.
- **Result: done; the expectation HELD** (axioms exactly `propext`, `Classical.choice`,
  `Quot.sound`). 1,468,389 declarations reachable (not counting the top); only 28 are not, the
  last 28 lines of the export. The two methods give the same set.
- To note for the morning:
  - `results/stage4-reductor-first.json` is 136 MB, over GitHub's 100 MB limit. Decide whether to
    commit it compressed, or not at all. It also sits in your OneDrive folder.
  - The sweep needed 2 passes, not the single pass FRAMEWORK.md Addendum 3 expected.
  - The sweep's JSON first held a second copy of the reached list (95 MB). After comparing the
    two, I replaced it with the list's SHA-256.

## Job 2: the test suite on main

21:46 to 21:50, `SHELF_MACHINE=timmy-pc-windows`, on main (`1a626b9`). Ledgers written to new
`results/overnight-*-results.md` files; the committed ledgers were not touched.

| Suite | Command | Result |
|---|---|---|
| Stage 1 (MVP) | `tests/run_all.py` | PASS, 24 of 24 |
| Stage 2 | `tests/run_stage2.py` | PASS, 7 of 7 as pre-registered |
| Stage 3 | `tests/run_stage3.py` | PASS, 13 of 13 |
| Stage 3b | `tests/run_stage3b.py` | PASS, 7 of 7 |
| Stage 4 | `tests/run_stage4.py` | PASS, 10 of 10 |
| Idea stamp | `tests/test_idea_stamp.py` | **FAIL**: 7 run, 2 failures, 1 error |
| Builder comparison | `tests/compare_builders.py` | PASS, all identical; 0 of 31 probes differ |
| Path finder | `tests/check_pathfinder.py` (ladder files copied to the scratchpad) | PASS |

**The idea-stamp failure (not fixed).** The test copies the repository's real
`ideas/LEDGER.md` and expects the first row it adds to be number 1. Since commit `7fae053`
(27 November, 22:52) the real ledger has a row, so new rows are numbered from 2:

- `test_stamp_then_check` and `test_second_stamp_numbers_and_duplicate_refused` look for row
  numbers 1 and 2 and find 2 and 3;
- `test_reveal_copies_exact_bytes_and_links` looks for `revealed/1-idea.md`.

Checked: the same 7 tests all pass against a copy of the ledger with its rows removed. So the
defect is in the test, not in `tools/idea_stamp.py`. A fix would have the test build its own
empty ledger. **Decision for the morning.**

## Job 3: stone 1 dry run on Linux

**SKIPPED.** `wsl.exe` is present, but no Linux distribution is installed (`wsl -l -v`:
"Windows Subsystem for Linux has no installed distributions"). Installing one would be
installing WSL, which you ruled out. `results/stone1-dryrun-wsl.md` was not written, and
nothing about STONES.md on Linux has been tested.

## Job 4: the cut export

- 21:52 Writer tested on the ladder (keep-all reproduces the export byte for byte; four real cuts re-index with nothing unreached). Estimated size about 61.6 GB; D: 216.7 GB free. Real run started.

- 21:52 to 22:39 Cut export written (2,820 s): 1,080,767,112 lines, 61,570,450,464 bytes,
  sha256 `307a7d8f930f6d4e89fbf4e20f014c1b3548826e96ab7da832f3bfd9cab19b03`.
- 22:39 to 22:51 Checked against the original export's stored pages: **MATCH**. The cut is
  byte for byte the first 1,080,767,112 lines of the original.
- **Result: done.** Written up in `results/stage4-cut-export.md`. Derived payload, no kernel
  check. D: has about 145 GiB free afterwards.

## End

- 22:52 Keep-awake process stopped. No Python, Lean or builder process left running.
- C: never went below 70.9 GB free.

