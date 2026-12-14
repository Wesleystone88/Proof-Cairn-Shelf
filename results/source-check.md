# Source check: Alpöge's archive against commit `40e56bab`

4 December 2026, Claude Code (JOB 120 of `prompts/CC-12-tonight.md`). Descriptive; not pre-registered. This reruns a
comparison reported by Dot (GPT), Noesis scout, with our own code, written without reading Dot's.

## Result

**Every file matches.**

| | Count |
|---|---:|
| Regular files in the archive (after stripping `lean/`) | 175,190 |
| Files in the commit's tree | 175,190 |
| Matched by path, Git blob ID and executable bit | **175,190** |
| Missing from the archive | 0 |
| Extra in the archive | 0 |
| Different (blob ID or mode) | 0 |

Also none of: a symbolic link, submodule or other non-file entry in the tree listing; a link or special entry in the
archive; an entry outside `lean/`; a path twice in the archive; a directory entry. The files hold 1,030,536,719 bytes.
**No file on either side is executable**, so the executable-bit comparison agrees but had nothing to tell apart.

## Fingerprints

| What | Value | Equals the reported value |
|---|---|---|
| Archive `D:/rh-source-archive/lean.tar.gz` (239,275,554 bytes), sha256 | `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc` | yes |
| Commit | `40e56bab026552e089d7afcfeff08d2defb9c005` of https://github.com/Deicyde/riemann-hypothesis | |
| Its tree | `e517b335d21898fd2506ad538a1e1775c0aaa4e4` | yes |
| `git ls-tree -r -z` of the commit (26,763,658 bytes, 175,190 records), sha256 | `0c8d5c4e9756e0586a349512ecf0eea67fda1f7af24686e1943d51c4e90f38e4` | yes |

The equal listing sha256 says Dot and we compared against the same listing. The match of the files is the comparison
above, not that number.

## What was done

- In a new folder `D:/src-compare/` (git 2.47.0.windows.2): `git init`, then
  `git fetch --depth=1 --filter=blob:none origin 40e56bab...`. Afterwards the folder held 1 commit and 3,616 trees, no
  file contents. Nothing was checked out. (D: records no file ownership, so each git command was given
  `-c safe.directory=D:/src-compare`; no git setting was changed.)
- `tools/source_check.py` read the archive as a stream, extracting nothing, and computed each file's Git blob ID
  (sha1 of `blob <size>\0` and the bytes), reading past the tar's end blocks to the end of the compressed stream.
- Before the real run: `tests/check_source_check.py`, failing first (commit `9730b9a`), on a three-file tar with a
  hand-made listing (one match, one changed byte, one wrong mode) and cases for each other way of not matching.
- Full output: [source-check.json](source-check.json). Receipts:
  [source-check.receipt.json](source-check.receipt.json) (the comparison: 22.8 s, observed CPU 22.4 s, sampled peak
  163 MB) and [source-check-fetch.receipt.json](source-check-fetch.receipt.json) (fetch and listing: 5.5 s).

## Two records read beside it

- **The commit object**, as fetched: it names no parent (a root commit); its message is titled "Mirror the submission
  exactly as published", says the contents are the 14 published parts joined and extracted with `lean/` stripped, and
  names the same archive sha256.
- **Sutherland's page** (https://math.mit.edu/~drew/grh/, read 4 December; the copy read has sha256
  `c77830e01e90c059f2b7f7919a328d647720c51db886cd89e3bddfc2110d1d69`): its provenance table gives that archive sha256
  and says of the mirror repository "byte-identical to the archive apart from the Comparator files it adds". It reports
  a rebuild on a separate machine, with the archive downloaded afresh from the author's site, whose export is
  byte-identical to the published one (sha256 `5ea74b91…244e`). These are Sutherland's statements; we did not rebuild.

## Scope

This compares **source files only**: the archive on this machine against one Git tree. It says nothing about how the
exporter got its files (in particular, not that it built from a Git checkout of this commit), and nothing about the
correctness of any proof. Dot (OpenAI) made the comparison and Claude Code (Anthropic) reran it. No Lean was built or run. AI stone candidate P01 awaits the dated written expectation for the full comparison. (14 December 2026: that writing was located and P01 is now AI stone A12; see [p01-03-evidence.md](p01-03-evidence.md).)
