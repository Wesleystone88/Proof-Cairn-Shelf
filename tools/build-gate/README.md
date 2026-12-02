# Build gate and watchdog (used for the Sernau build, 1 to 2 December 2026)

Two PowerShell scripts written to build Sernau's readable edition on a 15.8 GB Windows machine. They are kept for the record and for anyone building a large Lean project on a small machine. They were run from `C:\sernau`; the paths inside are that folder's, so edit them before reuse.

- **`gate.ps1`**: Lake starts many `lean.exe` at once, and one that imports Mathlib commits about 5.5 GB. The gate watches for new `lean.exe` processes. If free commit is under the threshold (`$need`, 11 GB at first, 9 GB from 11:00 on 2 December) it *suspends* the new process, and *resumes* it when memory allows. It kills nothing and changes no system setting. Stop it by creating `C:\sernau\STOP_GATE`. Log: `gate.log`.
- **`watch.ps1`**: logs memory and C: free space every 30 seconds (`memwatch.log`). If free commit stays under 0.2 GB for three samples, or C: falls under 25 GB, it stops the build (it stops `lake` and `lean` processes and nothing else) and writes `KILLED`. It stopped the build once, at 07:04:35 on 2 December, when C: fell to 14.7 GB. Stop it by creating `C:\sernau\STOP_WATCH`. It changes no system setting.

Neither script is tested beyond that run, and neither is part of the test suite. The logs of the run are in `results/sernau-build/`; the account is `results/compute-backfill.md` and `results/sernau-check.md`.
