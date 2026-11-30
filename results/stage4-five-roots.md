# Counting from the five theorems

Run 2026-11-30, 02:41 to 03:01 (1,223 s), as pre-registered in
[stage4-five-roots-prereg.md](stage4-five-roots-prereg.md) (commit `808f582`, pushed before the
run). Index `5a4ed377f5628622...`. Tool: `tools/closure_count.py`; full output in
`stage4-five-roots.json`.

**Prediction: HELD. (A) = 1,484,729, and the four unreached constants are the four named.**

| | Count | Constants |
|---|---|---|
| (A) | everything reached, the five theorems included | **1,484,729** |
| (B) | (A) minus the five theorems | **1,484,724** |
| (C) | (A) minus any theorem no other of the five reaches | **1,484,724** |
| | all constants in the export | 1,484,733 |

(B) and (C) are equal because **none of the five theorems is used by anything that any of the
five needs**, the other four theorems included.

## Not reached

All of them, 4 of 1,484,733. They are the last four declaration lines of the export:

| Constant | Kind |
|---|---|
| `Nat.lor` | def |
| `Nat.xor` | def |
| `String.mk._proof_1` | thm |
| `String.mk` | def |

The RH repository's `export-targets.txt` asks for `Nat.lor`, `Nat.xor` and `String.mk` by name;
`String.mk._proof_1` comes along with `String.mk`.

## Also

- Declaration lines reached: 1,468,414 of 1,468,418. The count of **constants** is larger than
  the count of lines because one inductive block line defines several constants.
- Axioms reached from all five together: `Classical.choice`, `Quot.sound`, `propext`.
- Names used but not defined in the export: 0.
- So the other four theorems add 24 declaration lines to what `riemannHypothesis` alone reaches
  (1,468,390 there, [stage4-reductor-first.md](stage4-reductor-first.md)).

## Rubinstein's number

(A) equals the 1,484,729 that Rubinstein gives. **This does not show how Rubinstein counted**:
it shows that this definition gives the same number. Counting every constant the export defines
and leaving out these four would give it too. (B) and (C) are 5 lower and do not match. As
pre-registered, no other definition was tried.

## Limits

- One method. It shares its rules and index reader with `path_find.py` (same author, Claude),
  and no kernel has checked anything here.
- Number and string literals are not counted as uses.
- The prediction was not blind: the pre-registration records what was already known, which left
  little room for another outcome.
