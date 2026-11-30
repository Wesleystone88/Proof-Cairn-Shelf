# Second overnight batch, 2026-11-30

Times are local. Committed later on 2026-11-30 as a record; at the time of the batch the
files it calls uncommitted were not committed.

## Final status (03:59): all seven jobs finished

| Job | Result |
|---|---|
| 1. Last night's open items | **Done**, on main (`7fd8962`). Idea-stamp test passes 7 of 7. |
| 2. File count | **Our source copy is only part of the release** (8,299 of 175,187 `.lean` files). |
| 3. Five-theorem count | **Prediction held: (A) = 1,484,729.** (B) = (C) = 1,484,724. |
| 4. Arena tests | **Builders agree on all 237, no crash.** 2 `good` tests refused (R4). |
| 5. Reading list | **2,448 declarations** (branch `reading-list`, `0b66e26`). |
| 6. Readable routes | **Done** (branch `readable-routes`, `3d787ec`). |
| 7. Weil neighbourhood | **154 of 255 reached**, 101 not in the export. |

**For you to decide:**
1. Whether to commit what Jobs 2, 3, 4 and 7 left uncommitted. Only Job 3's pre-registration
   (`808f582`) is on main.
2. `README.md` still says the reductor's first measurement "has not been run".
3. Our index format refuses two exports the arena calls valid (sparse or out-of-order ids).
4. Whether to merge `reading-list` and `readable-routes`.

C: never below 61.3 GB free. Nothing posted, deleted or changed in GitHub settings; no git
command in `../rh-source`.

## Set-up

- 02:26 Keep-awake process started (`SetThreadExecutionState`; no power setting changed). It
  notes C: free space once a minute. C: 70.7 GB free, D: 145 GiB free, on mains power.

## Job 1: settle last night's open items

- **Done**, committed and pushed to main as `7fd8962` (02:27).
- `tests/test_idea_stamp.py` writes its own empty ledger now: 7 of 7 pass; `ideas/LEDGER.md`
  bytes unchanged (sha256 `6f94ca97…`).
- Committed the results, the two tools, `stage4-reductor-first.json.gz` (13,093,054 bytes; the
  uncompressed sha256 `0d444d3a…` is in the `.md`; read back and compared before committing),
  and the first batch's log as `results/overnight-2026-11-29.md` (one line changed: it said it
  was not committed). The raw `.json` is in `.gitignore`.
- `fingerprint.py`: prints `Using any axiom    not captured` (four spaces, as you wrote it, so
  it sits one column right of the other rows). Real data still gives `de446933…` and 0, in both
  copies; the new line was tried on a throwaway copy with one list removed.
- `STONES.md`: "on Mac or Linux, use `python3`" added; both copies identical.
- **For the morning:** `README.md` still says the reductor's first measurement "has not been
  run". It has, and the results are now committed. Not changed, since you didn't ask.

## Job 2: the file count

- 02:27 to 02:28. **Done**: `results/rh-source-count.md` (uncommitted).
- **Our copy is only part of the release**: 8,299 `.lean` files and 1,309,003 lines on disk,
  against 175,187 and 17,374,215. It is a sparse checkout; git's recorded file list does match
  Sutherland's file count.

## Job 3: the five-theorem count

- `tools/closure_count.py` written; on the ladder it equals `path_find.py` for 117 single tops,
  and equals the union of five separate walks in 40 five-top trials
  (`tests/check_closure_count.py`). A first version of that check tried all 59,490 constants and
  would have taken hours, so I stopped it and sampled.
- 02:41 Pre-registration committed and pushed (`808f582`). It records that the prediction was
  not blind.
- 02:41 to 03:01 run. **Done. Prediction held: (A) = 1,484,729**; (B) = (C) = 1,484,724. The four
  unreached are `Nat.lor`, `Nat.xor`, `String.mk._proof_1`, `String.mk`.
- `results/stage4-five-roots.md` and `.json` (uncommitted, with the tool and its test).

## Job 4: the Lean Kernel Arena tests

- 03:01 to 03:02 run. **Done**: `results/arena-rehearsal.md` and `.json` (uncommitted).
- 237 tests from the official arena site (sha256 `c0c72c74…`). **The builders agree on all 237;
  no crash.** 235 accepted, 2 refused (R4).
- **Worth your attention:** the 2 refusals are `good` tests (sparse or out-of-order ids). Our
  format does not allow them. A format limit to decide on, not changed.
- Path finder ran on the 58 accepted `good` tests that have a theorem, all finished; 80 have no
  theorem, so it was not run on them.

## Job 5: reading list (branch `reading-list`)

- 03:03 to 03:04 run on the real index. **Done**, pushed as `0b66e26`, not merged.
- `riemannHypothesis`: **2,448 declarations to read**; 1,893 theorems met and not entered.
- **Your ladder expectation was slightly off:** `mul` is not on the ladder's list, correctly:
  the top's statement is `oddSum n + n = triSum n + triSum n`, with no multiplication. The list
  has `N`, `add`, `instAddN`, `oddSum`, `triSum`, plus 7 core things (`Eq`, `HAdd.hAdd`,
  `instHAdd`, `Add`, `Add.add`, `HAdd`, `outParam`).
- Two choices I made where your rule was silent: the top's own proof is not walked; an `opaque`
  gets its type only. Both are in the tool's docstring.

## Job 6: readable routes (branch `readable-routes`)

- Runs 03:08 to 03:29, then 03:29 to 03:52. **Done**, pushed as `3d787ec`, not merged.
  `path_find.py` unchanged. With both options off the copy passes `check_pathfinder.py`.
- **My first ten routes, fixed in advance, had nothing to fold**, so they showed nothing. I ran
  a second pass and added ten routes chosen *because* folding changes them, labelled as such,
  with counts over all names: 539,560 of the routes change.
- **151 folded routes visit a name twice.** Noted in the file, not fixed.
- Choices I made where your rule was silent: a private name's `_private.<Module>.0.` marking does
  not count as a helper part (otherwise every private declaration would fold away); a hop inside
  one block is labelled `same block`; "via proof" also covers a definition's value.

## Job 7: the Weil neighbourhood

- 03:57 (10 s). **Done**: `results/weil-neighbourhood.md` (uncommitted).
- Of 255: **154 reached** (9 to 36 hops, median 25), 101 not in the export, none in the export
  but unreached. The GL3MeanSquares (4) and LocalToGlobal (18) matches are all absent.
- **Limit:** the name map scanned only the partial source copy (Job 2), so 255 is not the whole
  release's count.

## End

- 03:59 Keep-awake process stopped. No Python, Lean or builder process left running.
