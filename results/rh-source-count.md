# Is our copy of the source the whole release?

2026-11-30. Plain file reads of `../rh-source` only; no git command was run there. Commit
recorded in its files: `e50d09817ad81469f737e8f637561e6ccf86c670`.

## Answer

**Part of it. About 4.7% of the `.lean` files are on disk.** The copy is a git "sparse
checkout": only a chosen set of folders was written out.

| | On disk under `src/` | Sutherland's count for the release | Share |
|---|---|---|---|
| `.lean` files | 8,299 | 175,187 | 4.7% |
| Lines | 1,309,003 | 17,374,215 | 7.5% |
| Files of any kind | 8,299 (all `.lean`) | | |
| Bytes | 67,076,289 | | |

Lines are newline characters; every file ends with one and none uses CRLF. Outside `src/`
there are 8 more files (README, config and list files), not counting `.git`.

| Under `src/` | Files | Lines |
|---|---|---|
| `Formalism` | 8,206 | 1,299,610 |
| `Development` | 90 | 9,338 |
| `Main.lean`, `Statements.lean`, `Challenge.lean` | 3 | 55 |

None of `src/`'s other top-level folders (`GroundTheory`, `Supplements`, `CompanionTheory` and
the rest that `lakefile.toml` names) is there.

## How we know it is part

1. **The sparse-checkout list.** `.git/config.worktree` turns sparse checkout on, and
   `.git/info/sparse-checkout` names the folders kept.
2. **Imports that lead nowhere.** The files here import 9,015 of the project's own modules;
   1,227 of those are not on disk. `Main.lean` imports `Supplements.Kernels.MainTheoremsAll`,
   which is not there. **This copy cannot be built.**
3. **Git's recorded file list** (`.git/index`, parsed as a plain file) lists 175,199 paths,
   of which 175,188 are `.lean` files under `src/`; 166,892 are marked "not written out".
   175,188 is Sutherland's 175,187 plus `Challenge.lean`, which the mirror added.

So the copy **records** the whole release's file list but **holds** only part of its text. The
clone is also partial (`partialclonefilter = blob:none`) and shallow.

## What we cannot check from here

- **The release's line count.** 17,374,215 cannot be recounted from this copy. An earlier
  report in our own notes (`rh-extraction/codex-blackbox-report.md`, 2026-11-21 or later)
  gives 17,374,242 lines for the complete tree including `Challenge.lean`; that file has 27
  lines, so the difference is exactly 17,374,215. READ, not recounted today.
- **Whether the files on disk are unaltered.** No file contents were compared with git.
- **Earlier notes that used the whole tree** (`rh-extraction/blackbox-map.md` among them) say
  all 175,187 files were read. That was evidently a fuller checkout than the one on disk now.
