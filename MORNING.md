# Morning handoff: 2026-11-27

*Written by Claude overnight. You asked me to "really think about what the main goal is"
and to have something ready for a more serious test. Here is what I took that to mean,
what got built, and what to run.*

## How I read the goal

The shelf has to work **on the real 61.5 GB RH export**, not toy files, and the first
serious test is two tools agreeing on real answers:
1. Put the export on the shelf as fingerprinted pages, tied to Sutherland's published
   hash.
2. Answer 39 questions in one pass.
3. Check 30 field answers byte for byte against **export-audit's** published answers (a
   different tool).
4. Back every claim with a breadcrumb receipt that's checked by reading only its lines.
5. Prove the file has no duplicate ids, which is what the receipts rest on.

Then comes **the blind round** that your rule needs (a different tool **and** an
outsider): fresh questions, our answers committed with a salt, and an outsider answering
without seeing ours.

## What's ready (all in this folder; nothing committed yet)

| | |
|---|---|
| STAGE3.md | The plan. §4 is the real-export pre-registration, written before any real run. |
| questions/stage3-rh.json | The 39 questions with their expected answers and where each expectation comes from. |
| tools/serious_test.py | Runs the whole thing with one command and writes the report. |
| tools/shelf_stream.py, lean_stream.py, path_check.py | The full-size shelf, the streaming tool and the receipt checker. |
| tools/alt/idcheck.awk, tools/adapters/export_audit_result.py | The second tools. |
| OUTSIDER.md | The guide for whoever becomes our outsider. |
| FRAMEWORK.md, Addendum 2 | Your two decisions from last night, in your words. |
| results/stage3-results.md | **13 of 13 tests pass** in my cloud workspace, and on the Linux VM on your PC (`stage3-results-pc.md`). |

**Things worth knowing first:**
- **Tools agree.** The new tool and export-audit agree on every field opening in the
  synthetic tests. They differ only in that export-audit's plain name printer writes
  numeric name parts as `#`. Your 26 Nov wrapper already prints them right, so the real
  comparison uses that output. It's a one-line fix in export-audit if you want it
  (`fullname`: print `numvals[n]` when `strid[n] == 0`).
- **"Own" depends on what you audit together.** export-audit treats every structure
  audited in the same run as "own". The new tool makes that an explicit setting
  (`own_structs`), and the real questions use the same list as your 26 Nov run, so the
  answers can match byte for byte.
- **Speed.** About 49 minutes for one full pass, from my measurements, against 153 for
  the old pipe-bound scan; your PC may differ. Ingest is about 10 minutes. The packed
  pages need about **15 GB on D:**.

## Paste 1: test on Windows, then commit tonight's work

```
In XPostCode\proof-cairn-shelf (don't edit any file):
1. Run the tests with Windows Python and keep the ledgers:
   - set SHELF_MACHINE=timmy-pc-windows
   - python -I -B tests/run_stage3.py stage3-results-windows.md
   - python -I -B tests/run_all.py mvp-results-windows-2.md and python -I -B tests/run_stage2.py stage2-results-windows-2.md (regression: must still be 24/24 and 7/7)
   If anything fails, don't change code; just report the failure lines.
2. Commit everything new or changed (git add -A; .gitignore keeps scratch out), with exactly this message:

Stage 3: the shelf at full size, and the real-export pre-registration

Packed page store, one-pass ingest of the .zst export, a streaming tool that
answers many questions in one pass (field openings with breadcrumb receipts,
survey, duplicate ids, struct fields), a receipt checker for any size, a second
"no id twice" tool in awk, an export-audit adapter, and serious_test.py.
STAGE3.md section 4 and questions/stage3-rh.json were written before any run
on the real export. FRAMEWORK.md Addendum 2 records Timothy's replication rule
(different tool AND outsider, committed blind) and why people bring compute.
OUTSIDER.md is the blind-round guide.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_0178jdv7TnmKXbk3Kk8REHQi

3. git push. Report the commit hash and the three test result lines.
```

## Paste 2: the serious test (about 1 to 1.5 hours, mostly waiting)

```
In XPostCode\proof-cairn-shelf:
1. pip install zstandard   (if pip can't, check that zstd is on PATH instead)
2. Check D: has at least 20 GB free. If not, stop and tell me.
3. Run (no other Lean or scan process at the same time):
   python -I tools/serious_test.py --store D:\rh-shelf --source D:\rh-data\solution.ndjson.zst --spec questions/stage3-rh.json --contributor timmy --machine timmy-pc-windows --out results/stage3-rh
   It ingests the export (about 10 minutes, printing progress), stops by itself if the hash doesn't match the published one, then answers all 39 questions in one pass and checks every receipt.
4. Don't edit questions/stage3-rh.json or STAGE3.md, whatever the result.
5. Commit results/stage3-rh.md, results/stage3-rh.json and results/stage3-rh-blind-round.json (not D:\rh-shelf) with the message "Stage 3: first run on the real RH export" plus the two attribution lines, then push.
6. Send me the whole of results/stage3-rh.md.
```

**Optional second tool** for the "no id twice" check. Run it afterwards, not at the same
time:
`zstd -dc --long=31 D:\rh-data\solution.ndjson.zst | awk -f tools/alt/idcheck.awk > results/stage3-rh-awk.json`.
Then run step 3 again with `--awk-result results/stage3-rh-awk.json`. It reuses the
ingested pages, so it's just one more pass.

## Paste 3: our side of the blind round (after paste 2; about 1 hour)

```
In XPostCode\proof-cairn-shelf:
1. mkdir D:\rh-private   (this folder must never be committed)
2. python -I tools/serious_test.py --store D:\rh-shelf --blind-spec results/stage3-rh-blind-round.json --contributor timmy --machine timmy-pc-windows --out results/blind-round-1 --salts D:\rh-private\blind-round-1-salts.json
3. Commit ONLY results/blind-round-1.json (the public commitments) with the message "Blind round 1: our commitments (values and salts kept private)" plus the attribution lines, and push.
```

After that, we look for an outsider and point them at OUTSIDER.md.

## What I did NOT do

- **No git, no D: drive, no runs on the real export.** I can't reach D:, and git is
  Claude Code's job.
- **No changes to export-audit or My-RH-proof.**
- **No edits to stage-1 or stage-2 code.** Their tests still pass: 24/24 and 7/7.
