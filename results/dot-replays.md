# Replaying two of Dot's checks: neither held on this machine

7 December 2026, Claude Code (JOBs 162 and 163), against [the pre-registration](dot-replays-prereg.md), commit
`764cd37`, pushed before either run. The checks are from Dot (GPT), Noesis scout. What a replay can show is that
bytes and quoted lines match Dot's receipts. Nothing here checks mathematics or any of Dot's comparisons.

| replay | verdict | what failed | time | sampled peak memory |
|---|---|---|---:|---:|
| A, `checks/puzzle/reproduce.py --fetch` | **NOT HELD** | 2 of 55 files have other bytes; 1 of 68 anchors is not on its page | 4.8 s | 123 MB |
| B, `checks/atlas/reproduce.sh` | **NOT HELD** | the diff is not empty: every line differs by a carriage return, and by nothing else | 24.3 s | not measured |

## Replay A

The script stopped at its first changed file and so printed no `HASH OK` or `ANCHOR OK` line at all
([its output](dot-replays-A.txt)). The counts below are from our diagnosis of the same downloaded files
([output](dot-replays-A-diagnosis.txt), `tools/replay_a_diagnose.py`), which does not change the verdict.

Files: 53 of 55 have the expected bytes. The two that do not:

1. `workbook.pdf` (`https://ultronozm.github.io/grh-workbook/grh-via-exercises.pdf`): expected
   `a5101a567792ff26e3d4c12ce515e842c594d8e93faa399df6f9e3481b3b60c0`, got
   `988fb6a2ccd5a329f06061e820dfcb01156d1adba3cbca6772fcac38bb1311ea`. The file now served says it was built on
   6 December 2026 from commit `2d9cdfb` of `ultronozm/grh-workbook` (827 pages): a moving address.
2. `clay` (`https://www.claymath.org/news/millennium-prize-problems-update/`): expected
   `5a81f433a9e0d54108f1b4a0ac1d69f5e7c1cf5ede94a6a962782b7445d30609`, got
   `8b6c997d89fc527aedc8a9c5b7876ca539cde484c5d55a83539f4bed81c7829d`. A web page; why it differs was not examined.
   No anchor is in it.

Anchors: 67 of 68 are at their lines or pages. The one that is not is in the changed `workbook.pdf`: "Theorem 5.4.3"
pinned to page 44; in today's file the words are on pages 45, 46, 53, 54 and 56. No new bytes or page numbers were
substituted into Dot's lists.

The diagnosis reads PDFs with xpdf 4.00 and `-enc UTF-8`; the script, which never reached its anchors, would use
`pdftotext` without that option. So "67 of 68" is not a run of Dot's anchor test, and Dot used Poppler.

## Replay B

`diff -u` against `L5-source-matrix.md` printed all 861 lines as changed ([the diff](dot-replays-B.diff)), exit 1:
**NOT HELD** by the rule. This was foreseen in the pre-registration: Windows Python writes CRLF line endings.

Diagnosis, beside the verdict: `diff --strip-trailing-cr` on the same two files is empty, and the regenerated file
with CRLF turned into LF equals the expected file byte for byte (SHA-256
`df2022337821408e0a3f2e0e06fed9b947cff2cfe104cd3d4d56d29ae23aedfe`). So the same source headers, links and file
hashes were regenerated from the pinned sources.

Environment, as pre-registered and with no file changed: `PYTHONUTF8=1`, `core.autocrlf=false` for the script's git
commands. `python3` was on PATH (3.14.5), so the script was not pointed anywhere else.

The receipt for B saw only 2 processes and 0.03 s of processor time: the work done under Git Bash was not visible to
the sampler. Its wall time is good; its memory and processor figures are not, and none is claimed.

A run on Linux, or one that writes LF, would be expected to give an empty diff. That has not been done.

Receipts: [A](dot-replays-A.receipt.json), [B](dot-replays-B.receipt.json). Downloads and working copies are in
`D:/dot-replays/`.
