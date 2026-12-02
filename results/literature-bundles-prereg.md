# Epstein's literature-bundle count, replicated on the original export (pre-registration)

Written by Claude in chat on 2 December 2026. Committed before any count, and never edited after.

**The claim.** J. Epstein's blueprint of the original archive (github.com/jae-63/rh-alpoge-blueprint, BLUEPRINT.md) says the archive states 195 theorems of the form `foo_of_literature (O) : Foo`, where `O` is a bundle of type `OpenLiteratureStatements`, and that only 4 of the 195 use a field of `O`.

**Data.** The original export (sha256 5ea74b91…) and our index of it (5a4ed377…).

**Counting rules.** A *literature theorem* is a theorem whose name's last part ends in `_of_literature` and which has a binder whose type's head constant has the last name part `OpenLiteratureStatements`. It *uses its bundle* if, following that binder through every declaration it is passed to as an argument (and on through their corresponding binders), some projection of it, a field, is reached. Reported but not predicted: how many mention the binder at all in their proof term.

**Expectations.** Each is HELD or NOT HELD.
- E1. There are exactly 195 literature theorems.
- E2. Exactly 4 of them use their bundle.

A different count is listed in full, with the names on each side, and investigated, never explained away. A difference that comes from the counting rule is a finding about the claim, not a reason to change the rule.
