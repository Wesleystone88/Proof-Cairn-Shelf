# Pre-registration: per-field reads of OpenLiteratureStatements in riemannHypothesis's cone

Written 3 December 2026, 10:40 (New York), by Claude in chat for Timmy, before any count by us. The rule was agreed
with jackyreaps (James) by X DM on 3 December 2026; he runs his own tool (meta-codex `#audit_fields`, with a counter
he is adding to `Core/FieldProjection.lean`). This file is copied verbatim into the repository and committed before
our counter is written or run. Nobody on our side looks at James's numbers until our counts are committed.

## The rule (James's wording, 3 December)

1. **Per-field count:** declarations in `riemannHypothesis`'s active cone that directly read `<field>` via
   `Expr.proj` or the `OpenLiteratureStatements.<field>` accessor.
2. **Whole-structure eliminator count (separate line):** declarations in the active cone invoking
   `OpenLiteratureStatements.rec` or `.casesOn`.

So a destructuring `let ⟨a, _, …⟩ := s` credits no field; it shows up only on line 2.

## How we read it (fixed now)

- **Index:** our RH index `D:\rh-index-pcs1` (fingerprint `5a4ed377…`), Sutherland's published export of Alpöge's
  proof (`solution.ndjson`, sha256 `5ea74b91…`, Lean 4.33.1).
- **Cone:** every declaration reachable from `riemannHypothesis` through the types and values (proof terms) of the
  declarations reached.
- **Directly read:** the reading occurs in the declaration's own type or value; nothing is credited through a helper.
  A `proj` counts for field f when its structure is `OpenLiteratureStatements` and its index is f's.
- **Excluded from line 1:** the accessor declarations `OpenLiteratureStatements.<field>` themselves. We also print
  each field's count with its own accessor included (at most +1 per field), labelled as such.
- **Line 2:** `.rec` and `.casesOn` counted together, excluding the declarations `.casesOn` and `.recOn` themselves.
  A `.recOn` use, if any, is listed beside it and not added.
- **Two numbers on every line:** all declarations, and named declarations only. A declaration is auxiliary (left out
  of "named") if, after dropping a leading `_private.<module>.<n>` prefix, any part of its name begins with `_` or
  matches `match_<n>`, `proof_<n>` or `eq_<n>`.
- **Also printed, descriptive:** for each field, the same count with value-only occurrences.

## What counts as a match

A match is: for every field, line 1 equal between the two tools, and line 2 equal, in the same breakdown (all, or
named only). We compare named-only first, because auxiliary declarations differ between Lean versions. Before
comparing, both sides state their Lean version and which tree they ran on (the full proof, or an extracted copy).
If those differ, the result says so next to the numbers. A mismatch is reported as a mismatch. Any explanation found
after comparing is labelled post hoc.

## Not decided here

Whether a match becomes a stone in the catalogue, with James's name on it, is up to James and Timmy.

## Addendum, 3 December 2026, 10:45 (New York), before any count by us

Original text above: sha256 `9d5a951c1350f5704826364192e368b91b710085d9b389ffc37fb6c97ac70b94`. Added because James
said (10:41) that he ran on his own extraction of the proof's files in X-files, not the full archive, and that his
counter compiles.

- **Comparison root:** the top theorem James names in his extraction. We run the same rule from the declaration of
  the same full name in our index. If that name is not in our index, there is no comparison, and we say so.
- **Our own result still runs as planned** from `riemannHypothesis`, and is reported separately.
- **Before calling anything a match,** we record James's Lean version, the list of files or declarations he
  extracted (if he shares it), and the axioms his root depends on (`#print axioms`). If his copy adds an axiom, a
  `sorry` or a rewritten definition, the result says so next to the numbers.
- Everything else above stands unchanged.

## Addendum 2, 3 December 2026, 11:55 (New York), before any count by us

Previous text: sha256 `90af101fba8159eace61400285216094a6428b8e3ec335cb1eeafb2fc7d20e0b`. James said (11:48) that his
counter now prints total and named-only on every line, and that his named-only filter drops `_private`, `_proof_N`,
`match_N`, `_cstage` "etc.", and that he has not yet run it on `OpenLiteratureStatements`.

- **A third number on every line:** named-only with James's filter as well as ours. His filter, as far as stated:
  drop any declaration whose name contains `_private`, `_proof_<n>`, `match_<n>` or `_cstage`. If he sends his exact
  list before our run, we use that list for this column instead and record it here.
- **Match on the filter both used.** We compare like with like: his named-only against our "James's filter" column.
  Our own named-only column is reported beside it, not used for the match.
