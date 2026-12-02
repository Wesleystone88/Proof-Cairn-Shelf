# Compute backfill: what our runs cost, from the logs (from log, partial)

Descriptive, written 2 December 2026 by Claude Code (JOB 82 of `prompts/CC-8-receipts.md`, branch `receipts`). **Every row below is "from log, partial"**: it holds only what the log states (a start and an end, a duration, a peak where one was logged). Nothing here was measured by a receipt; the receipt wrapper (`tools/receipt.py`) exists from today, and every heavy run from now on carries one.

**Machine.** The logs name one machine, the laptop (`SHELF_MACHINE=timmy-pc-windows`, on mains power). Its hardware is stated in the 2 December entry of `results/overnight6-log.md`: 15.8 GB RAM, 4 cores and 8 threads, a 6.5 GB pagefile; Windows 11. The older logs do not repeat it. Runs on the Codex side, on other machines (Sutherland's, Rubinstein's) and by other people are not here.

**Basis column.** `stated`: the log gives the duration. `start-end`: the log gives start and end times (to the minute, mostly) and the duration is their difference, so it can be wrong by up to a minute each way. A window can include waiting or work between commands.

## Total

| | Wall time |
|---|---|
| Rows with a stated duration | 3:56:56 (3.95 h) |
| Rows derived from a start and an end | 20:36:19 (20.61 h) |
| **All 51 rows below** | **24:33:15 = 24.6 wall-hours** |
| of which the Sernau build, three attempts | 11:40:49 = 11.7 wall-hours |

This is a floor: it leaves out everything in "Not counted" below. Runs that overlapped (the index-only counts ran while the build was going) are counted in full, so it can also count a little twice; none of those overlaps is longer than a minute except the Sernau build itself, which has its own rows.

## Energy, as an estimate only

**ESTIMATE, not a measurement.** wall-hours x the assumption of `specs/L8-compute-receipts.md` (5 to 15 W per busy thread, 10 W as the middle). A wall-hour here is not a CPU-hour: this log does not say how many threads were busy. The build ran up to 8 `lean.exe` at once; most other runs were one Python or C process.

| If busy threads were | 5 W per thread | 10 W per thread | 15 W per thread |
|---|---|---|---|
| 1 for the whole time | 0.12 kWh | 0.25 kWh | 0.37 kWh |
| 8 for the whole time | 0.98 kWh | 1.96 kWh | 2.95 kWh |

So the range is wide (about 0.1 to 3 kWh on these assumptions); a wall-meter reading on one known run would narrow it. The Sernau build alone, 11.7 wall-hours, is 0.1 kWh at 10 W with one busy thread and 0.9 kWh with eight.

## The 1 to 2 December Sernau build, in full

All from `results/overnight6-log.md` and the files in `C:\sernau` (`memwatch.log`, `gate.log`, `build-times.log`, `build-attempt1.log`, `build-attempt2.log`, `build.log`, `cache-get.log`, `lc.res.json`). 15.8 GB RAM machine; one `lean.exe` that imports Mathlib commits about 5.5 GB (the log's measurement); Lake has no jobs limit.

| Time | What happened |
|---|---|
| 00:10 to 00:12 | Lean 4.35.0 installed (`elan`), nothing else downloaded for the toolchain. |
| 00:13 to 00:20 | `lake exe cache get`: 9,031 files from Mathlib's cache; C: fell to 52 GB. |
| 00:22:59 to 00:24:29 | **Attempt 1.** First `lake build`, no gate: Lake started up to 8 `lean.exe` at once; my watchdog stopped it when free commit fell to 0.65 GB (C: 47.8 GB). Nothing lost, Lake keeps what it finished. |
| 00:26:40 | The gate (`gate.ps1`) started: it suspends each new `lean.exe` that would not fit in free commit and resumes it when memory allows; it kills nothing and changes no system setting. (A short watchdog instance also ran 00:26:40 to 00:27:11; the log does not say why.) |
| 00:27:24 | **Attempt 2.** `lake build` under the gate (free-commit threshold 11 GB) and the watchdog (`watch.ps1`, which logs every 30 s and stops the build if free commit is under 0.2 GB or C: under 25 GB). |
| 07:04:35 | **Watchdog stop.** C: fell from 33.7 GB to 14.7 GB in about a minute while 8 `lean.exe` ran (their working sets summed to 8.73 GB); free commit 0.31 GB. Cause not found; the pagefile's peak was 3.7 GB. C: was back at 43 GB at once. 678 of 804 own modules were done. About 6.6 wall-hours. |
| 07:05:23 | **Attempt 3 (restart).** Lake resumed. With the gate at 11 GB it made about 6 modules an hour. |
| 11:00 | Timmy closed other programs and said to keep the build going with the gate at 9 GB; I set it (`gate.ps1` last changed 11:00:20). |
| 12:07:31 | `Build completed successfully (9852 jobs)`, exit 0. About 5.0 wall-hours for this attempt. |
| 12:08 to 13:33 | Gate and watchdog kept running during the export, kernels and index (below); they stopped at 13:33 (`gate.log` ends 13:33:01, `memwatch.log` 13:33:28). C: free at the end: 43.7 GB (it was 63 GB before the build). |

Attempts 1 to 3 together: 11:40:49 = 11.7 wall-hours (00:22:59 to 12:07:31 is 11:44:32 on the clock, since the gaps between attempts are not run time). The checks after the build (export 501 s, `leanchecker` 2,408 s with a 6.6 GB peak, nanoda 553 s with 7.7 GB, index 100 s, Challenge build 420 s) are separate rows below.

## Every run with a stated time or window

| # | Date | Run | Start | End | Basis | Wall time | Wall seconds | Peak memory (as logged) | Source |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 29 Nov | path_find.py on the RH index | 21:05 | 21:26 | stated | 0:21:25 | 1285 | 10.6 GB working set | `overnight-2026-11-29.md` |
| 2 | 29 Nov | Reductor backward sweep (2 passes) | 21:27 | 21:44 | stated | 0:17:27 | 1047 | not logged | `overnight-2026-11-29.md` |
| 3 | 29 Nov | Test suites on main (7 pass, 1 fails) | 21:46 | 21:50 | start-end | 0:04:00 | 240 | not logged | `overnight-2026-11-29.md` |
| 4 | 29 Nov | Cut export of the RH proof (61,570,450,464 bytes) | 21:52 | 22:39 | stated | 0:47:00 | 2820 | not logged | `overnight-2026-11-29.md` |
| 5 | 29 Nov | Cut export checked against the original's pages | 22:39 | 22:51 | start-end | 0:12:00 | 720 | not logged | `overnight-2026-11-29.md` |
| 6 | 30 Nov | File count of the source copy | 02:27 | 02:28 | start-end | 0:01:00 | 60 | not logged | `overnight-2026-11-30.md` |
| 7 | 30 Nov | Five-theorem count (closure_count.py) on RH | 02:41 | 03:01 | start-end | 0:20:00 | 1200 | not logged | `overnight-2026-11-30.md` |
| 8 | 30 Nov | Arena tests, 237 files, both builders | 03:01 | 03:02 | start-end | 0:01:00 | 60 | not logged | `overnight-2026-11-30.md` |
| 9 | 30 Nov | Reading list of riemannHypothesis | 03:03 | 03:04 | start-end | 0:01:00 | 60 | not logged | `overnight-2026-11-30.md` |
| 10 | 30 Nov | Readable routes, first pass | 03:08 | 03:29 | start-end | 0:21:00 | 1260 | not logged | `overnight-2026-11-30.md` |
| 11 | 30 Nov | Readable routes, second pass | 03:29 | 03:52 | start-end | 0:23:00 | 1380 | not logged | `overnight-2026-11-30.md` |
| 12 | 30 Nov | Weil neighbourhood | 03:57 | 03:57 | stated | 0:00:10 | 10 | not logged | `overnight-2026-11-30.md` |
| 13 | 30 Nov | Ladder cuts (JOB 8), three cuts | 10:20 | 10:21 | start-end | 0:01:00 | 60 | not logged | `overnight3-log.md` |
| 14 | 30 Nov | Full suite on microscope | 10:52 | 11:01 | start-end | 0:09:00 | 540 | not logged | `overnight3-log.md` |
| 15 | 30 Nov | Full suite on spine merged into main | 11:14 | 11:24 | start-end | 0:10:00 | 600 | not logged | `overnight3-log.md` |
| 16 | 30 Nov | Full suite on microscope merged into main | 11:25 | 11:34 | start-end | 0:09:00 | 540 | not logged | `overnight3-log.md` |
| 17 | 30 Nov | nanoda baseline on the ladder export (refused) |  |  | stated | 0:00:20 | 20 | not logged | `overnight3-log.md` |
| 18 | 30 Nov | nanoda diagnostic, ladder export, 59,487 constants (accepted) |  |  | stated | 0:00:18 | 18 | not logged | `overnight3-log.md` |
| 19 | 30 Nov | Challenge export indexed, Python builder | 11:43 |  | stated | 0:00:23 | 23 | not logged | `overnight3-log.md` |
| 20 | 30 Nov | Challenge export indexed, compiled builder | 11:43 |  | stated | 0:00:08 | 8 | not logged | `overnight3-log.md` |
| 21 | 30 Nov | Challenge reading lists | 11:44 |  | stated | 0:00:03 | 3 | not logged | `overnight3-log.md` |
| 22 | 30 Nov | RH reading lists for the statement check | 11:44 | 11:45 | stated | 0:00:31 | 31 | not logged | `overnight3-log.md` |
| 23 | 30 Nov | closure_count rerun (five roots) on RH | 15:38 | 15:59 | stated | 0:20:58 | 1258 | not logged | `overnight3-log.md` |
| 24 | 30 Nov | RH spine, C walker (JOB 14; walk 611 s, tree and report 803 s) |  |  | stated | 0:13:23 | 803 | not logged | `spine-rh-record.md` |
| 25 | 30 Nov | RH inner cut Nat.exists_infinite_primes: mark 54 s, check 38 s, write 403 s; nanoda 0.3 s |  |  | stated | 0:08:15 | 495 | 10.5 GB (cut export) | `rh-inner-cut.md` |
| 26 | 30 Nov | RH inner cut irrational_sqrt_two: mark 55 s, check 38 s, write 404 s; nanoda 1.3 s |  |  | stated | 0:08:18 | 498 | 10.6 GB (cut export) | `rh-inner-cut.md` |
| 27 | 30 Nov | RH inner cut Complex.exp_pi_mul_I: mark 55 s, check 37 s, write 403 s; nanoda 2.0 s |  |  | stated | 0:08:17 | 497 | 10.7 GB (cut export) | `rh-inner-cut.md` |
| 28 | 30 Nov | Kept declarations of the three RH cuts hashed in the original, one pass |  |  | stated | 0:00:20 | 20 | not logged | `rh-inner-cut.md` |
| 29 | 30 Nov | Leanchecker on the six cuts (six runs, 0.2 to 9.6 s each; total not stated, counted as 6 x 9.6 s at most) |  |  | stated | 0:00:58 | 58 | 48 to 150 MB per run | `overnight4-log.md` |
| 30 | 30 Nov | Axiom footprint of the RH export | 23:05 | 23:48 | start-end | 0:43:00 | 2580 | not logged | `overnight4-log.md` |
| 31 | 1 Dec | RH spine again with the C walker and --tree (walk 544 s) | 04:32 | 04:44 | stated | 0:12:18 | 738 | not logged | `day5-log.md` |
| 32 | 1 Dec | Name patch speed, timing runs (three alternating runs each) | 04:57 | 10:18 | start-end | 5:21:00 | 19260 | not logged | `day5-log.md` |
| 33 | 1 Dec | Name patch speed, ambiguity count | 10:18 | 10:24 | start-end | 0:06:00 | 360 | not logged | `day5-log.md` |
| 34 | 1 Dec | Suite after merge, JOB 51/53 (window 21:38 to 22:08, includes one failed rerun) | 21:38 | 22:08 | start-end | 0:30:00 | 1800 | not logged | `overnight6-log.md` |
| 35 | 1 Dec | Mathlib name list from C:\rhc (read only) | 23:46 | 23:52 | stated | 0:05:00 | 300 | not logged | `overnight6-log.md` |
| 36 | 1 Dec | Full suite on main, 26 steps, ALL PASS | 23:53 | 00:09 | start-end | 0:16:00 | 960 | not logged | `overnight6-log.md` |
| 37 | 2 Dec | elan toolchain install, Lean 4.35.0 | 00:10 | 00:12 | start-end | 0:02:00 | 120 | not logged | `overnight6-log.md` |
| 38 | 2 Dec | lake exe cache get (9,031 files; C: fell to 52 GB) | 00:13 | 00:20 | start-end | 0:07:00 | 420 | not logged | `overnight6-log.md` |
| 39 | 2 Dec | Sernau build, attempt 1: stopped by my memory watchdog (free commit 0.65 GB, C: 47.8 GB) | 00:22:59 | 00:24:29 | stated | 0:01:30 | 90 | 8 lean.exe at once; one commits about 5.5 GB | `overnight6-log.md; C:\sernau\memwatch.log` |
| 40 | 2 Dec | Sernau build, attempt 2 under the gate (11 GB), watchdog stop at 07:04:35 (C: fell to 14.7 GB, free commit 0.31 GB; 8 lean.exe, 8.73 GB working set; 678 of 804 own modules done) | 00:27:24 | 07:04:35 | start-end | 6:37:11 | 23831 | lean working sets summed 8.73 GB at the stop | `overnight6-log.md; C:\sernau\memwatch.log, gate.log` |
| 41 | 2 Dec | Sernau build, attempt 3, restart (gate 11 GB, then 9 GB from 11:00); Build completed successfully, 9852 jobs | 07:05:23 | 12:07:31 | start-end | 5:02:08 | 18128 | gate held free commit above 9 GB | `overnight6-log.md; C:\sernau\build.log, gate.log` |
| 42 | 2 Dec | PrintAxioms.lean (lake env lean) | 12:08 | 12:08 | stated | 0:00:43 | 43 | not logged | `overnight6-log.md` |
| 43 | 2 Dec | leanexport of the five theorems (4,486,595,522 bytes) | 12:09 | 12:18 | stated | 0:08:21 | 501 | not logged | `overnight6-log.md` |
| 44 | 2 Dec | leanchecker --from-export on the Sernau export | 12:20 | 13:00 | stated | 0:40:08 | 2408 | 6,629 MB working set | `overnight6-log.md; C:\sernau\lc.res.json` |
| 45 | 2 Dec | nanoda strict on the Sernau export |  | 13:00 | stated | 0:09:13 | 553 | 7.7 GB working set | `overnight6-log.md` |
| 46 | 2 Dec | Compiled index build of the Sernau export | 13:10 | 13:12 | stated | 0:01:40 | 100 | not logged | `overnight6-log.md` |
| 47 | 2 Dec | lake build Challenge | 13:15 | 13:19 | stated | 0:07:00 | 420 | not logged | `overnight6-log.md` |
| 48 | 2 Dec | leanexport of Challenge |  |  | stated | 0:00:56 | 56 | not logged | `overnight6-log.md` |
| 49 | 2 Dec | ModuleOf on the Sernau environment |  |  | stated | 0:01:24 | 84 | not logged | `overnight6-log.md` |
| 50 | 2 Dec | spine_fast.py with --tree on the Sernau index | 13:23 |  | stated | 0:00:21 | 21 | not logged | `overnight6-log.md` |
| 51 | 2 Dec | literature_bundles.py on the RH index (L1) | 04:25 | 04:35 | stated | 0:00:07 | 7 | not logged | `day7-log.md` |
| | | **Total** | | | | **24:33:15** | **88395** | | |

Row 29 (leanchecker on the six cuts) is a bound, not a stated total: the log says 0.2 to 9.6 s each, so six runs are counted as 58 s (6 x 9.6 s, rounded up). Row 24 is the RH spine of JOB 14: its 803 s is from `spine-rh-record.md`.

## Not counted: runs the logs mention without a time

| When | What | Source |
|---|---|---|
| 27 to 28 Nov | everything before the first timed log (the MVP, stage 2 to 4 test runs; mvp-history.md lists them without times) | `mvp-history.md and the ledgers` |
| 30 Nov to 2 Dec | the other full-suite runs: `results/suite-*` holds 75 ledger files, five per run, so about 15 runs, plus the session ledgers; none holds a time | `day5-log.md, day5b-log.md` |
| 30 Nov | ladder cuts through nanoda; RH-cut review runs; catalogue check (16 OK); CorGK reading lists; tests on every branch | `overnight3-log.md` |
| 30 Nov to 1 Dec | download and join of the 14-part source archive (239,275,554 bytes) | `overnight4-log.md` |
| 30 Nov | clause-watch rehearsal (a 2.6 GB temporary file), module split, hostile files | `overnight4-log.md` |
| 1 Dec | binder-blind fingerprint run, reading-list runs, spine-below checks | `day5-log.md` |
| 1 Dec | the Microscope data rebuild (once) | `overnight6-log.md` |
| 2 Dec | L2 (Fact audit) and L3 (background load) runs, the Sernau statement check, and the spine's later steps: the logs give a time only where counted above | `day7-log.md` |

The figure is therefore a floor. In particular, the full test suite was run many times (the 26-step suite takes about 16 minutes: 23:53 to 00:09 on 1 December is the only run with both times logged); counting those would add several wall-hours.

## What this shows, and what it does not

- It shows that the Sernau build, 32 minutes on Sutherland's 16-core machine by his page (`specs/L8-compute-receipts.md`, section 3), took 11.7 wall-hours here, most of it waiting under the memory gate on a 15.8 GB machine. The two figures come from different places (his page, our logs); neither was measured by a receipt.

- It does not show energy. The energy rows are an assumption times wall time.
- It does not check any log: these are the numbers the logs state, copied; where two logs disagree I have not looked for the cause.

