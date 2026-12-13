# The Proof Microscope on the main chain of the readable edition

8 December 2026, Claude Code, hub memo 20261208-008. Expected beforehand:
[microscope-rh-prereg.md](microscope-rh-prereg.md) (commit `8fd653f`, pushed before the index was opened; not edited).
Receipt of the build: [microscope-rh.receipt.json](microscope-rh.receipt.json). The page is
`samples/proof-microscope/rh.html`. **Not published, not merged, not reviewed.**

This is a map of which declarations use which, with quoted captions. No mathematics was checked, and nothing was
built or checked by Lean in this work.

## Against the expectations

| | Expected | Result |
|---|---|---|
| P1 | the 28 roots resolve in the readable index and are reached | **HELD**, 28 of 28 |
| P2 | each root's shortest route passes through its listed immediate dominator | **HELD**, 27 of 27 (the top has none) |
| P3 | building twice gives identical bytes | **HELD** |
| P4 | each root's statement is the text at the linked lines | **HELD**, 28 of 28 |
| P5 | every receipt is that line of the export | **HELD**, 93 of 93 |
| P6 | the Microscope tests pass on the ladder data and the chain data | **NOT HELD on the first run**; passes after a fix to a test |

**P6.** Ladder: 15 of 15 on the first run. Chain: 11 of 12 on the first run. The failing test compared Dot's quoted
words with `heavy-branch-statements.md` and took the quotation mark `> ` off each line but not the bare `>` on a blank
line, so none of the eleven earlier restatements matched. The data was not changed. After the fix the whole file ran
again: 12 of 12.

## What is in the data

| | |
|---|---|
| Declarations `riemannHypothesis` reaches, itself included | 216,559, as in [sernau-spine.md](sernau-spine.md) |
| Declarations in the data | 47: the 28 roots and 19 in between |
| Direct uses among them | 49 |
| Export lines receipted | 93 |
| Statements copied | 46 of 47; the other is `New.Selmer.oddClassBound._proof_3`, a name no source declares |
| Build, with the receipt check against the export | 113 s, sampled peak 1.3 GB; two builds before it was kept |

Of the 15 steps of the trunk, 14 are direct uses. The one that is not: `exists_mFoldTwist_hasDenominatorsLe` reaches
`sphericalCompat_of_odd` through `exists_isMainSummand_descentPair`, `sphericalCompat_std` and the private
`exists_attached_mul_prod_X_sub_C`.

## Choices made, for a reviewer to question

- A "side region" is shown as its head declaration with its size. Its members are not in the data.
- In-between declarations are those on one shortest route from the top. There may be others.
- No node is coloured as checked. The machine check of the edition ([sernau-check.md](sernau-check.md)) is linked once,
  at the top of the page.
- Codex's verdicts are shown as their one word. The reasons are in reviews that are not published, so for a
  "matches with a difference" the page says only to go by the Lean statement. That includes
  `exists_galRep_charpoly_eq_of_forall_embedding`, whose difference Codex called the most consequential.
- Lean's own statement text is shown without its docstring and without the file's `variable` lines.

## Found on the way

- The first build left out the statement of a private in-between declaration: the filter compared the name without its
  `_private` marking. Seen in the output, fixed, rebuilt; only that statement and the tool fingerprint changed.
- The ladder data had gone stale (day 5, test 11). Rebuilt: only `tool_fingerprint` differs from the committed data.

## Before it could be published

1. **The "check this step" link uses `stone-1.md`, which is written for the ladder's fingerprint.** The link replaces
   its title and body, but GitHub will still give the issue that template's label, "first stone". A template of its own
   would read better.
2. **The link has not been tried on GitHub.** Its address was checked here (template, name, pin, statement, no
   restatement or verdict, at most 4,626 characters), but no issue was opened.
3. The sentence "No human stone has been laid on any step shown here" is fixed text and must change with the first one.
4. Publishing is its own memo.
