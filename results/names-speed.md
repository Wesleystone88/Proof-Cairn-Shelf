# The name patch: speed and ambiguity on the RH index

2026-12-01, branch `names-speed`. **Measured only. The patch is not adopted and is not on this branch.**

The patch is Codex's (OpenAI), `codex-lane/patches/names.patch`, sha256
`abdbe92777c7129edcbdbd62edca9cd79a3ceb33d9b584f0ce8095d3e631108d`. It was applied to a throwaway copy of
`main`. Claude Code wrote the timing script (`tools/names_speed.py`) and ran it.

## In short

- **Bulk lookup of 1,000 names: about 31 times slower** with the patch (6.48 s to 203.75 s).
- **1,000 single lookups: about 18% slower** in total (2,851 s to 3,350 s).
- **No RH constant name is ambiguous**: 0 of 1,484,733. So there are no examples to give.

## Method

- Index: RH, fingerprint `5a4ed377…`, on `D:`. Windows 11, Python 3.10.6.
- Names: 1,000 constant names drawn with seed 20261201 from all 1,484,733.
- Three runs each, alternating unpatched and patched, one process at a time, 04:57 to 10:18.
- Each run: one unmeasured lookup first; then (a) 1,000 `find_name` calls, each timed; then (b) one
  `find_names` call with all 1,000 names on a newly opened index (so an empty name cache).

## Times, in seconds

"Spread" is the lowest and highest of the three runs.

| Measure | Patch | Run 1 | Run 2 | Run 3 | Median | Spread |
|---|---|---|---|---|---|---|
| (a) 1,000 single lookups, total | no | 2,866.3 | 2,851.3 | 2,839.7 | **2,851.3** | 2,839.7 to 2,866.3 |
| | yes | 3,350.2 | 3,363.8 | 3,327.6 | **3,350.2** | 3,327.6 to 3,363.8 |
| (a) median single lookup | no | 2.857 | 2.843 | 2.828 | **2.843** | 2.828 to 2.857 |
| | yes | 3.152 | 3.165 | 3.126 | **3.152** | 3.126 to 3.165 |
| (b) one bulk lookup | no | 6.48 | 6.47 | 6.48 | **6.48** | 6.47 to 6.48 |
| | yes | 203.69 | 204.47 | 203.75 | **203.75** | 203.69 to 204.47 |

The totals differ by more (18%) than the medians (11%), so some patched lookups are slowed much more than
the typical one. The slowest single lookup was about 3.4 s unpatched and 5.1 s patched in every run. In every
run the bulk lookup returned 1,000 entries and no single lookup raised a refusal. **Whether each returned id was
the drawn one was not recorded**, so these runs do not show the lookups were correct. (After Codex's review the
script was changed to compare every returned id with the drawn one and to fail otherwise; these runs were not
repeated with it.)

**A likely cause of the bulk figure, from reading the patch and not profiled:** for each name whose last part
matches, it compares every query sharing that part, and computes the uncached Lean spelling (`name_lean`)
again each time the plain spelling does not match. Common last parts would make that large.

## Ambiguous names

**What was counted:** for each constant, its printed name (`name_full`); a name is ambiguous if the patched
lookup of that text would match more than one name anywhere in the table of 14,065,150 names.

**Result: 0.** The 1,484,733 constants also have 1,484,733 different printed names.

- The count does not call the patched lookup once per name (far too slow). It compares both spellings the
  patch accepts for a plain query, `name_full` and `name_lean`, across the whole table.
- The patch matches a query containing `«` or `»` differently. **No RH constant name contains either**, so
  that route does not arise here.
- Control: on a tiny export with two constants both printed `A.b.c`, the count reports 1 and the patched
  lookup refuses the name. (The control script is not in the repository.)

## What this does not cover

- Names that are not constants, and spellings a person might type that are not a constant's printed name.
- Whether patched and unpatched lookups returned the same name id: only the number found was recorded.
- Other exports: one with such name collisions would give a different count.
- The patch's own tests: 3 pass, 1 skipped (the comparison with a pinned Lean, not requested).
- One machine, with the files likely already cached by the operating system. Other programs were not
  controlled.
