# Changes

First run: 2026-11-28, Lean 4.33.1 (already installed; selected with
`ELAN_TOOLCHAIN`, elan's settings unchanged).

## Ladder.lean

**No changes.** It checked cleanly as written, with 0 errors. No move,
definition or statement was edited.
sha256 `201b2f562d9fd32f57a6e801ac3e7f088b64f877d3eba0a2a54d3f338066b2e8`

## watch.py

Two changes, both in the extra section the script appends to its own copy
(`Ladder_watch.lean`). The original is kept as `watch.py.orig`.

1. **Add `import Lean` as the first line of the watch copy.**
   Reason: the run stopped with `ERROR in watch file line 469: Unknown
   identifier 'Elab.Command.CommandElabM'`. The appended `#eval` block uses
   Lean's metaprogramming library, which was not imported. It ships with the
   toolchain, so nothing was downloaded. `Ladder.lean` still has no imports.

2. **`ci.value?` became `ci.value? (allowOpaque := true)`.**
   Reason: on Lean 4.33.1, `value?` returns nothing for a theorem without this
   flag. The script would have finished normally with every theorem's list of
   used constants (`uses_kernel`) empty, and the printed summary would not have
   shown it. This was fixed before it was observed here; it is the same
   behaviour seen earlier in another project.
