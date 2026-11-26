# Proof Shelf local MVP: run history

Every full test run that changed the result is logged here, including failures.
Nothing is removed from this file.

## 2026-11-26, run 1 (cloud workspace, Linux, Python 3.13.18): 23 of 24 passed

- **T10 FAILED.** A run whose input page had been deleted after the run was reported
  `ELIGIBLE` instead of `BLOCKED`.
- **Cause:** the eligibility check looked only at the objects a run record names directly.
  The run names the *page table*, which was still present; the missing object was a *page*
  listed inside that table.
- **Fix:** added `piece_status()`, which treats a page table as missing or corrupt when any
  of its pages is, and used it in `run_eligibility()` and `check_integrity()`.
- Fixtures, expected outcomes and the test itself were not changed.

## 2026-11-26, run 2 (same machine, after the fix): 24 of 24 passed

See `mvp-results.md`.
