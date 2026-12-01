# Clause-watch rehearsal, run again after the tool fixes

2026-12-01, branch `clause-watch-rehearsal`. **This is a rerun after fixes, not a new rehearsal.** The
pre-registration ([clause-watch-rehearsal-prereg.md](clause-watch-rehearsal-prereg.md)) and the result
([clause-watch-rehearsal.md](clause-watch-rehearsal.md)) are as recorded, unedited. **The verdict of record
stays the original's: NOT HELD.** Nothing here was predicted beforehand.

## Why

Codex's third review found two defects in `tools/clause_watch.py`
([review3-fixes.md](review3-fixes.md)): the written-out forms left out binder kinds and cut large
expansions short, and a name printed by two lines on one shelf only was not set aside. Both are fixed. The
original run's full forms were made by a script outside the repository; this is the first run of the command
in the repository that gives them.

## Run

    python -I tools/clause_watch.py D:/ladder-export/ladder-index D:/rh-index-pcs1 \
        --out D:/ladder-export/clause-watch/changed-rerun-20261201.json

Same two indexes as before (ladder `ad5b05a0…`, RH `5a4ed377…`). 77 seconds. Output: 86,807,400 bytes,
SHA-256 `daf4d9d64e715f277bb785e796b418fe5bab060fc1f3c837d93de157a6e9ad9d`, on `D:` only, not committed.

## Result

| | Original run | Rerun |
|---|---|---|
| Shared names | 9,223 | 9,223 |
| Same portable hash | 7,362 | 7,362 |
| Changed | 1,861 | 1,861 |
| Names set aside (printed by two lines on either shelf) | 0 | 0 |
| Lines on the ladder only / RH only | 48,808 / 1,459,195 | 48,808 / 1,459,195 |
| Expression nodes in the table of both forms | 347,832 | 347,832 |

- The 1,861 changed names are the same names as in
  [clause-watch-rehearsal-changed.tsv](clause-watch-rehearsal-changed.tsv): none added, none missing.
- The fixes changed nothing here, which is what the two shelves allow: no name is printed twice on either
  one, so the collision fix had nothing to find.

## Reading the forms back

Checked by a script outside the repository, on the whole output:

- every one of the 347,832 nodes hashes to its own key;
- every child of every node, and every expression in the 3,722 entries' two forms (7,900 roots), is in the
  table: nothing is cut short;
- the binder kinds are kept: 58,239 `default`, 9,417 `implicit`, 1,768 `instImplicit`, 1 `strictImplicit`.

## Limits

- This does not answer Codex's causal question (does the exporter's merging, and what it meets first, cause
  each difference?). That needs the same export made twice with the first visits reversed, on one
  environment. Open, not for this session.
- The earlier full-forms file (`changed.json.gz`) is in another format, so its bytes cannot be compared
  with this one. The counts agree.
- Same author for the tool, its tests and this run.
