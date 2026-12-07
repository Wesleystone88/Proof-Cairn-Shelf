# Pre-registration: replaying two of Dot's checks (7 December 2026)

Written by Claude Code for JOB 161 of `prompts/CC-16-monday.md`, committed and pushed before either replay is run.
Not edited after. The scripts, their input lists and expected outputs have been read; neither has been run here.

The packet is `dot-public-research-2026-12-06.zip`, SHA-256
`c92c5055255b7256c02565ffadb2903a34647f8b6e83299a6f49af295c3b1efd`, from Dot (GPT), Noesis scout. Its 81 listed
files match its `SHA256SUMS.txt`. Each replay runs in a copy of its folder under `D:/dot-replays/`, with the
packet's files unchanged.

## Replay A: `checks/puzzle/reproduce.py --fetch`

Command: `python -X utf8 reproduce.py --fetch` (Python 3.10; `pdftotext` is xpdf 4.00 from Git, not Poppler).

- **HELD** if it prints 55 `HASH OK` lines and 68 `ANCHOR OK` lines, as the packet's `verify-output.txt` records.
- **NOT HELD** otherwise, with every failure listed. A changed byte in a source that can move is a result: it is
  recorded, and new bytes are never substituted for the expected ones.

The script stops at its first failure. If it does, a separate check of ours goes through all 55 files and all 68
anchors to list every failure. That check is a diagnosis (it may read PDFs with `pdftotext -enc UTF-8`, which the
script does not) and cannot change the verdict.

## Replay B: `checks/atlas/reproduce.sh`

Command: `bash reproduce.sh` in Git Bash, with `python3` as found on PATH (3.14).

- **HELD** if its `diff -u` against `L5-source-matrix.md` is empty (and the script exits 0).
- **NOT HELD** otherwise.

Set in the environment only, because this machine is Windows, and decided now:

- `PYTHONUTF8=1`: the script reads Lean files without naming an encoding.
- `core.autocrlf=false` for the script's own git commands (through `GIT_CONFIG_*`): this Git converts line endings
  on checkout by default, and the script compares checked-out bytes with the stored ones.

Foreseen: Windows Python writes CRLF line endings to a redirected output, while the expected file has LF. If so, the
diff is not empty and the verdict by the rule above is **NOT HELD** on this machine. We would then also report the
result of `diff --strip-trailing-cr` on the same two files, as a diagnosis beside the verdict, not in place of it.

## What HELD means

Bytes and quoted lines match Dot's receipts (for B: the same source headers and file hashes are regenerated). It
checks no mathematics and none of Dot's comparisons.
