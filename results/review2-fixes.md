# Codex's second reviews: what reproduced, and what was fixed

2026-12-01, branch `review2-fixes`, not merged. The reviews are Codex's (OpenAI), made by reading the code
and running nothing. Claude Code wrote each control as the review describes it, ran it on the unchanged
code, committed the failing test, then the fix.

**All six items marked MUST reproduced, and all six are fixed.** The inner-cut review marks none.

| MUST | Control (test) | On unchanged code | Fix |
|---|---|---|---|
| Catalogue 1: a repeated identical check earns repeated stones | `tests/check_catalog.py` 11 | reproduced: counted twice | the same check written twice on one item is refused (`schema/manifest.json` says `uniqueItems`) |
| Catalogue 2: an index with an empty file list reads OK | `tests/check_catalog.py` 12 | reproduced | an index folder must hold a `pcs-index/1` manifest naming exactly that format's tables |
| Statement check 1: targets are compared one way only | `tests/check_statement_check.py` 1 | reproduced: silent one way, a crash the other | targets compared both ways; missing or empty coverage is never clean |
| Statement check 2: the concrete control | `tests/check_statement_check.py` 2 to 4 | 4 reproduced (an unresolved name was ignored); 2 and 3 already passed | unresolved names are reported and the result is not clean |
| Spine 1: reports are written before the checks finish | `tests/check_spine.py` E | reproduced | `--json` and `--md` are written only after every requested check passes |
| Spine 2: the regression input | `tests/check_spine_fast.py`, diamond and stream | the reader took a repeated record and a trailing byte; the diamond and the removed edge already passed | the reader refuses both |

## Limits of these fixes

- Catalogue 1 refuses **literal** repeats only. Two records of one act that differ in date or scope are
  still counted twice. The review's stronger suggestion (a unique evidence or occurrence id) was a SHOULD.
- Statement check, control 3: the review also asks that rewriting only the binder still leave a mismatch.
  That rewrite was a one-off investigation, not a tool in the repository, so only the comparison was tested.
- The compiled and Python walks are still compared only on small exports.

## The full suite, run once after all six fixes

The job asked for the suite after each fix. It was run once, at the end; each fix had its own test file run
before its commit.

**18 of 19 steps pass. One fails:** the Microscope test `test_11_same_bytes_every_time` ("data/ is out of
date"). The Microscope data records a fingerprint of six tool files, `spine.py` among them, and a fix here
changes `spine.py`. A fresh build differs from the committed data in **one field only**,
`source.tool_fingerprint`. The data was **not** rebuilt: that is for Timothy to decide before this branch is
merged.

`tests/check_statement_check.py` is new and passes. Stage 3 first showed one test skipped (it looks for
`export_audit.py` beside the repository, and this run was in a copy elsewhere); rerun with its path given,
13 of 13. `tools/catalog.py check` on the real copies: 16 OK.

## Published results

No file under `results/` was regenerated, and none would change: the catalogue rebuilds to the same files;
the spine's reports have the same content; and the two saved statement comparisons come out the same apart
from two new, empty fields.

## Not acted on (SHOULD and NOTE)

| Review | Kind | In one line |
|---|---|---|
| catalogue | SHOULD | the tool checks the labels of a check, not that its evidence exists or covers the claim |
| catalogue | SHOULD | count checks by distinct evidence or occurrence ids, in every list the same way |
| catalogue | NOTE | the three earlier MUST cases are addressed in the source |
| catalogue | NOTE | the version 0 record's counts are the fixture's own; neither case above shows they changed |
| statement check | SHOULD | the tool alone cannot show "nothing else differs"; say what established it |
| statement check | SHOULD | bind comparisons to verified input tables (unresolved names are now reported; the tables are still not verified) |
| statement check | NOTE | what the hashes cover; a referenced constant counts by name, so the list's coverage matters |
| statement check | NOTE | the published scope is as stated; save the per-definition diffs |
| spine | SHOULD | make a wrong edge stream diagnosable (the two cases named are now refused) |
| spine | SHOULD | endianness, `ferror` in the size loops, and no measured peak memory |
| spine | NOTE | the 96.51% excludes the top; the three deletion checks are nested and reuse the same edges |
| spine | NOTE | the two walkers' rules agree on reading |
| inner cut | SHOULD | bind marks, checker settings, top and cut digest in one receipt |
| inner cut | SHOULD | further controls: a closed cut of the wrong theorem, a changed mark, a fourth axiom |
| inner cut | NOTE | the recorded times show a verification step ran, not that the writer used the same marks |
| inner cut | NOTE | the recorded settings and outcome support the report; Codex had no driver to read |
| inner cut | NOTE | which check shows what: only the strict checker speaks to missing dependencies |
| inner cut | NOTE | Codex's snapshot of that branch was empty |
