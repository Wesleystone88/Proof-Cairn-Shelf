# `CorGK` inside the RH export

2026-11-30. Reading only, from the reference index (`5a4ed377...`). The question came from a public remark by Matt Greenberg that a theorem in the RH proof "denoted CorGK" gives the best-known growth bound on the K-groups of the integers. The remark was passed to this project; it was not looked up or checked here, and nothing here says what `CorGK` states in mathematical terms.

**This is a dependency map, not a check of the mathematics.**

## What carries the name

One name ends in `CorGK` exactly. A case-insensitive search turns up one more, and no others.

| Full name | Kind | What it is |
|---|---|---|
| `UpperTheory.V.U3.CorGK` | def | a proposition (its type is `Prop`): the statement |
| `UpperTheory.V.U3.corGK` | thm | its type is `PropGK -> CorGK` |

**`corGK` is conditional.** It proves the statement *given* `UpperTheory.V.U3.PropGK`. No other declaration's type ends in `CorGK`, so the export declares no theorem that states `CorGK` with no hypothesis.

Where the route below uses it, in `UpperTheory.V.Z.J.count_i_of_printed_bound_k_kato_automorphy`, `corGK` is handed `UpperTheory.V.Z.J.propGK_of_numberU3U_of_oneCharU`. That theorem assumes two more propositions (`NumberU3U_s`, `OneCharU_s`), and the theorem using it assumes four things of its own. The chain of assumptions goes on and was **not** followed to its end, so this note does not say what would be needed to state `CorGK` outright.

## (a) Does `riemannHypothesis` reach it?

Yes, both. Shortest routes, helper names folded (`path_find_readable.py --via --fold`). Read downwards; each name is used by the next.

The theorem, 12 hops:

```text
UpperTheory.V.U3.corGK
  -> UpperTheory.V.Z.J.count_i_of_printed_bound_k_kato_automorphy   [via proof]
  -> UpperTheory.V.HV.DescentVanishingReductions.vwin_of_hypotheses_H_E_alt   [via proof]
  -> UpperTheory.V.HV.DescentVanishingReductions.v_window_of_automorphy_csd_ss_mono_odd   [via proof]
  -> UpperTheory.V.v_window_of_literal_automorphy_n   [via proof]
  -> UpperTheory.One.Join.v_window_of_depth_zero_residual_bc_cm   [via proof]
  -> UpperTheory.One.Join.automorphic_window_of_inputs   [via proof]
  -> UpperTheory.One.vwin_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

The statement, 13 hops:

```text
UpperTheory.V.U3.CorGK
  -> UpperTheory.V.U3.countI   [via statement]
  -> UpperTheory.V.Z.J.count_i_of_printed_bound_k_kato_automorphy   [via proof]
  -> UpperTheory.V.HV.DescentVanishingReductions.vwin_of_hypotheses_H_E_alt   [via proof]
  -> UpperTheory.V.HV.DescentVanishingReductions.v_window_of_automorphy_csd_ss_mono_odd   [via proof]
  -> UpperTheory.V.v_window_of_literal_automorphy_n   [via proof]
  -> UpperTheory.One.Join.v_window_of_depth_zero_residual_bc_cm   [via proof]
  -> UpperTheory.One.Join.automorphic_window_of_inputs   [via proof]
  -> UpperTheory.One.vwin_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter_of_row   [via proof]
  -> UpperTheory.FinalTheorems.everyCharacter   [via proof]
  -> allChi   [via proof]
  -> rhOfAll   [via proof]
  -> riemannHypothesis   [via proof]
```

## (b) Reading list

The definitions to read to trust what each one says (`tools/reading_list.py`).

| Top | Declarations to read | Theorems met and not entered | Full list |
|---|---|---|---|
| `CorGK` (the statement) | 3,335 | 3,521 | [list](corgk-reading-list-statement.md) |
| `corGK` (the theorem's statement) | 3,337 | 3,521 | [list](corgk-reading-list-theorem.md) |

## (c) How many declarations does it need?

`tools/path_find.py`, not counting the top. No names used but undefined.

| Top | Declarations | Theorems | Definitions | Inductive blocks | Opaque | Axioms | Quot |
|---|---|---|---|---|---|---|---|
| `corGK`, the proof | 40,816 | 30,707 | 9,270 | 808 | 24 | 3 | 4 |
| `CorGK`, the statement | 40,773 | 30,668 | 9,266 | 808 | 24 | 3 | 4 |

The proof needs everything the statement needs, plus `CorGK` itself and 42 more declarations. The statement alone already needs 30,668 theorems, because proofs sit inside the definitions it is built from.
