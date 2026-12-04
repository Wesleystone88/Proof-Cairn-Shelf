# The Fact inputs in the original archive (pre-registration)

Written by Claude in chat on 2 December 2026. Committed before any count, and never edited after.

**The claim.** Adriazola's reconstruction (docs/EXTERNAL_THEOREMS.md, 21–22 November) counts 54 `instance : Fact _` declarations in the archive, and says each hides an input from the statements that use it.

**Data.** The original export (sha256 5ea74b91…), our index of it (5a4ed377…), and Mathlib's name list at the archive's Mathlib commit (D:\mathlib-names\mathlib-modules.tsv, sha256 37243213…).

**Counting rule.** A *Fact constant* is a constant in the export whose type has the head constant `Fact`, and whose name is neither in Mathlib's name list nor in Lean's core (`Init`, `Std`, `Lean`). The export keeps no instance attribute, so instances are counted by their type.

**Expectation.** E1: there are exactly 54 Fact constants. HELD or NOT HELD; a different count is listed in full and investigated.

**Descriptive only.** For each Fact constant: its proposition, the head constant of the term that proves it, whether `riemannHypothesis` reaches it, and its spine region.
