# The RH Microscope is published

13 December 2026, Claude Code, for hub memo 20261209-001, which Timmy approved on 12 December
(`20261209-001.d001`, pinned to `923ff02`). Page: https://wesleystone88.github.io/Proof-Cairn-Shelf/rh/

## What was done

- `microscope-rh` at `923ff02` merged into `main` with `--no-ff` (`3336259`), pushed; the branch deleted here and on
  GitHub.
- The page's four files copied byte for byte into `docs/rh/`; `tests/check_website_rh.py` added to the suite. It was
  seen to fail on a copy with one line added, then to pass again.
- A front-page link beside "Watch the Odd Ladder", with the words the memo proposed. The README rows say what the page
  is. Published in `2cf41a8`.

## Checks

- On the merge commit, before pushing: 29 of 30 quick checks passed. `receipt` failed once on a timing line
  (`observed_cpu_seconds >= 2.5 (got 2.172)`); the merge does not touch the receipt tool or its test, and the check
  passed with 0 failures when run alone. Pushed after that.
- With the website changes: 31 of 31 quick checks passed. The full suite was not run.
- On the live site: the four files under `rh/` equal the repository's, the front page links to `rh/`, and the page's
  links to the two earlier reviews, the BATCH-20 template file, the machine check and `step-check.md` answer 200.

## Not done, not known

- The "check this step" link has not been tried on GitHub by us (it needs a signed-in session).
- Codex has not read the published page; its review read the 8 December version.
- Codex's "should" items are still open (`microscope-rh-fixes2.md`).
