# Sernau's readable edition, built and checked on this machine

Run 1 and 2 December 2026 by Claude Code, after `results/sernau-replication-prereg.md` (committed and pushed at 21:38 on 1 December, before any download; not edited). Target: `lsernau/grh-lean` commit `72fead102f663d5c7a407964a13dc0cf9d977207`, folder `grh`, Lean v4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.

## Result

| | Expectation | Result |
|---|---|---|
| E1 | `lake build` finishes with no error and no `sorry` warning | **HELD** |
| E2 | each of the five theorems of `src/Main.lean` depends only on `propext`, `Classical.choice`, `Quot.sound` | **HELD** |
| E3 | the export is accepted by Lean's `leanchecker --from-export` and by nanoda | **HELD** (nanoda also printed one pretty-printer error, see below) |
| E4 | every definition behind `riemannHypothesis` is identical (strict fingerprint) between the proof export and an export of `Challenge.lean` in the same environment | **HELD** |

## E1: the build

- `elan toolchain install leanprover/lean4:v4.35.0` (Lean 4.35.0, commit `eb6cafb7…`); the repository cloned at the pinned commit; `lake exe cache get` in `grh\` (exit 0; nine packages cloned from leanprover-community repositories, 9,031 files from `https://cache.mathlib.org/mathlib4-master`; nothing else contacted).
- `lake build`: **9,852 jobs, "Build completed successfully", exit 0**, 0 errors. 804 of the edition's own modules plus Mathlib's replayed ones. The final log has ten warnings, of two kinds: one "Unused tactic linter" note on `New/OneLift/ComparisonOperator/ProductsSpan.lean:99:44`, and nine "imports ... consider adding `module`" notes, one on each of nine source files (inventory below). Not one line of the build log contains `sorry`.
- The build needed three starts. This PC has 15.8 GB of memory and about 22 GB of commit, and one `lean.exe` importing Mathlib commits about 5.5 GB; Lake has no jobs limit, so I wrote a gate (`C:\sernau\gate.ps1`) that suspends each new `lean.exe` that would not fit and resumes it later (it kills nothing and changes no system setting), and a watchdog (`C:\sernau\watch.ps1`) that stops everything if free commit or C: gets too low. The first start (00:22) was stopped by the watchdog before the gate existed; the second ran from 00:27 to 07:04, when the watchdog stopped it because C: fell for one minute from 33.7 to 14.7 GB (cause not found); the third (07:05) was stopped by nobody and finished at 12:07, with the gate at 11 GB, then 9 GB from 11:00 (Timmy closed other programs). Lake keeps what it has finished, so no work was repeated. Logs: `C:\sernau\build.log`, `build-attempt1.log`, `build-attempt2.log`, `memwatch.log`, `gate.log`.

### Warning inventory, one line per retained log

Added 2 December 2026 after Codex's review C18; counted from the copies on branch `sernau-files`, `results/sernau-build/` (the originals in `C:/sernau` have been deleted). A "warning" is a line starting `warning:`. **This corrects two sentences of this file:** it said the final build's warnings were one linter note and one `module` note on `Statements.lean` (there are nine such notes), and that the `Challenge` build gave two `sorry` warnings (it gave five).

| Log | Which run | Warnings | Of which `sorry` | `module` import notes | Unused-tactic notes | sha256 (first 16) |
|---|---|---|---|---|---|---|
| `build-attempt1.log` | first start, stopped | 2 | **0** | 2 | 0 | `952805dff9d3c02c` |
| `build-attempt2.log` | second start, stopped at 07:04 | 9 | **0** | 9 | 0 | `eac05595e6693f3b` |
| `build.log` | third start, completed, 9,852 jobs | 10 | **0** | 9 | 1 | `dfaae4368e2d7cd4` |
| `challenge-build.log` | separate: `lake build Challenge`, for E4 only | 6 | **5** (`Challenge.lean` lines 7, 10, 13, 16, 19) | 1 | 0 | `6989e2e4f1aab98a` |

The warnings of the three starts overlap (Lake replays a finished module's messages), so they are not added up. E1 is about the build of the edition and reads as before: no error, no `sorry` warning. The five in the `Challenge` build are the five theorem statements, which that file leaves unproved on purpose.

## E2: axioms

`lake env lean scripts/PrintAxioms.lean` (43 s; output `C:\sernau\printaxioms.out`): `riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re` and `LFunction_eq_zero_re_of_isPrimitive` each "depends on axioms: [propext, Classical.choice, Quot.sound]".

## E3: export and kernels

- `lake env leanexport Main -- <the five names>` (lean4export 3.1.0, format 3.1.0, from the toolchain; nothing built): 8 min 21 s; `D:\sernau-export\grh.ndjson`, **4,486,595,522 bytes, 82,339,526 lines, sha256 `a28b40e7e90aa8477b01294d0afce119d1756d42b582c17a009f85694493396e`**.
- `leanchecker --from-export` (the 4.35.0 toolchain's; it prints no version): "Lean default kernel accepts the solution", exit 0, 2,408 s, peak working set 6.6 GB.
- nanoda (`nanoda_bin` 0.4.19 from the same toolchain; `tools/nanoda_check.py --strict`, the three axioms permitted, any other a hard error, Nat and String extensions on, 4 threads): exit 0, 553 s, peak working set 7.7 GB: "Checked 222117 declarations with no typechecker errors, 1 pretty printer errors: Unable to print axioms". The printer line is nanoda's message that it could not print the axioms list; it is not a type error. In session 3 the 4.36.0 nanoda refused a baseline export for `Lean.trustCompiler`; this strict run did not. Output `D:\sernau-export\nanoda-strict.json`.
- Our index of it (compiled builder, 100 s): `D:\sernau-export\index`, **fingerprint `d852456763f84224e2d684570f1bfeb7da29425340ec4194a4393bb74197c8b9`**; 216,567 declarations (axiom 3, def 36,442, inductive 2,662, opaque 81, quot 4, thm 177,375).
- I did not run `leanchecker-paranoid`.

## E4: the statement check

- Built `Challenge` (`lake build Challenge`, 7 min; five `declaration uses sorry` warnings, one per theorem, expected) and exported it: `lake env leanexport Challenge -- <the five names>`, 56 s, `D:\sernau-export\challenge.ndjson`, 354,906,655 bytes, 6,568,046 lines, sha256 `36521fa07ed71ed1464c27d5639ffe588f6744cf302f1a4c3a3456aab36ac6b4`; index fingerprint `5cb282dea31ff912122cacce35be13a59e2cc0d60f36ca6b8c8d5084d808b141`.
- `tools/statement_check.py read` on both indexes for the five theorems, then `compare` (output `D:\sernau-export\sc\compare.txt`): **exit 0. For every one of the five, no name is on one side only, no hash differs, the statement hashes are the same, nothing undefined.** Reading-list sizes: `riemannHypothesis` 2,453 declarations, `riemannZeta_eq_zero_re` 2,453, `LFunction_ne_zero_of_half_lt_re` 2,530, `LFunction_eq_zero_re` 2,527, `LFunction_eq_zero_re_of_isPrimitive` 2,569. This is the strict (binder-names-included) fingerprint, as pre-registered; both exports were made in the same environment, which is what the pre-registration asks for; I did not also run the binder-blind fingerprint.
- Comparator: `comparator.json` is in the repository, but no comparator is among the tools the toolchain put on this machine (`lake comparator` exists in Lake 5.0.0 but needs the comparator and its sandbox, which I did not install), so I did not run it.

## Descriptive: the earlier challenge export, and what Mathlib's version changed

Compared with the earlier challenge export (`D:\rh-challenge`, sha256 `bd484ac9…`, built against Mathlib `0df444a…`, index `56efa780…`), for `riemannHypothesis` only (`D:\sernau-export\sc\compare-old-new.txt`; exit 1 because it found differences, which is what it is for):

| | |
|---|---|
| Reading list, earlier export / this one | 2,448 / 2,453 declarations |
| Names only in the earlier one | 76 (e.g. `Eq.casesOn`, `Nat.recOn`, `IsWellFounded`, `MonoidHomClass.toMonoidHom`) |
| Names only in this one | 81 (e.g. `AddHomClass`, `Bool.not`, `Decidable.isTrue`, `ESeminormedAddMonoid`) |
| Names in both whose strict hash differs | 816 |
| Names in both with the same hash | 1,556 |
| The statement of `riemannHypothesis` itself | **the same hash** in both |

So `RiemannHypothesis` as a statement has the same strict hash across the two Mathlib versions while 816 of the 2,372 definitions on its reading list differ in the strict hash. I have not investigated why (a strict hash records binder names and kinds, and Mathlib changes both; some of the 816 will be renamings and not changes of meaning), so "816" is an upper bound on definitions that changed in meaning, not a count of them.

## Not done

- No kernel was run on the `Challenge` export (it has `sorry`).
- Nothing was merged; no tag, no release.
