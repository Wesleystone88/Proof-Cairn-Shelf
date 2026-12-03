# Sernau's readable edition, checked on this machine (pre-registration)

Written by Claude in chat on 1 December 2026. Committed before any download or build, and never edited after.

**What.** lsernau/grh-lean at commit 72fead102f663d5c7a407964a13dc0cf9d977207, folder `grh` (the readable edition, about 300,000 lines), with Lean v4.35.0 and Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679, both as the repository pins them.

**Why.** To check it ourselves rather than take others' word, and to get a spine we can read through the edition's own GUIDE. These repeat checks that others report (Rubinstein's page, 26 November: the shortened proof compiled, three axioms, six kernels). They are replications, not new tests.

**Expectations.** Each is HELD or NOT HELD. Anything NOT HELD is reported in full, never explained away.
- E1. `lake build` finishes with no error and no `sorry` warning.
- E2. `scripts/PrintAxioms.lean`: each of the five theorems in `src/Main.lean` depends only on `propext`, `Classical.choice` and `Quot.sound`.
- E3. The export is accepted by Lean's own leanchecker (`--from-export`) and by nanoda.
- E4. Every definition behind `riemannHypothesis` in the proof's export is identical (our statement check, strict fingerprint) to the same definition in an export of the edition's `Challenge.lean`, made in the same environment.

**Not predicted (descriptive only).** Declaration counts, the spine's shape, and where the GUIDE's named theorems sit.

**On the "only scaffolding" question.** The edition's own README says it follows the original's method but proves many steps by other arguments. So tonight measures; it does not test whether only scaffolding was removed.
