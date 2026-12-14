# Five small Mathlib theorems, exported, cut and checked: what is expected, written before the run

14 December 2026, Claude Code. Memo 20261214-003 of the Noesis Hub, branch `mathlib-easy-pieces`. Committed and pushed
before any of the five is exported, and not edited afterwards. **The run has not happened.** It needs Timmy's approval
of its own memo (`lean-build`).

## The five pieces

Each is in one of the modules of [mathlib-easy-pieces.md](mathlib-easy-pieces.md), at Mathlib
`8c740df8d725e8bfa3274974892f27f0d4e6b6cf`. Timmy may swap any of them before the run
([mathlib-easy-pieces.json](mathlib-easy-pieces.json)). The plain words are mine and
are not checked; the Lean statement is what counts.

| Declaration | In plain words | Authors named in the file |
|---|---|---|
| `List.Palindrome.reverse_eq` | reversing a palindrome gives the same list | Chris Wong |
| `Nat.two_mul_ne_two_mul_add_one` | twice a number is never one more than twice a number | Floris van Doorn, Leonardo de Moura, Jeremy Avigad, Mario Carneiro |
| `lt_of_lt_of_le` | in a preorder, a < b and b ≤ c give a < c | Leonardo de Moura |
| `List.length_lookmap` | `lookmap`, which changes items of a list, keeps its length | Parikshit Khanna, Jeremy Avigad, Leonardo de Moura, Floris van Doorn, Mario Carneiro |
| `PLift.down_inj` | two wrapped values are equal exactly when their contents are | Johannes Hölzl, Mario Carneiro |

## What the run does

[The workflow](../.github/workflows/mathlib-pieces.yml) on a GitHub runner: Mathlib's source at the commit, its
prebuilt files for the five modules (`lake exe cache get`, which builds Mathlib's small download tool and compiles no
Mathlib), then [tools/mathlib_pieces.py](../tools/mathlib_pieces.py): for each piece, `leanexport` of what the
declaration needs, an index, the cut test used for the Odd Ladder (`tools/ladder_cut_test.py`, which uses
`tools/cut_export.py`), nanoda (strict), Lean's own kernel (`leanchecker`), and a damaged copy that both kernels must
reject.

**One change to the memo's plan.** The memo names nanoda as the independent kernel and asks for LEAN-CONFIRMED. The
catalogue gives a cut that level only for Lean's own kernel (rule of 30 November). So the run uses both.

**Tried beforehand:** the driver was run on this PC on one Lean core theorem, `Function.Injective.comp` (not one of
the five), with the Lean 4.36.0 toolchain already installed. Every step held, and the cut was the same bytes as the
export. So an export of one theorem's needs may already be the cut.

## Expectations, for each of the five

| | Expected | NOT HELD if |
|---|---|---|
| E1 | The export succeeds | the exporter fails or writes nothing |
| E2 | Both index builders give identical files for the cut | they differ or one fails |
| E3 | Every declaration kept in the cut has the portable hash it had in the export (the same statement and proof) | one differs |
| E4 | Cutting the cut again gives the same bytes | they differ |
| E5 | The axioms in the cut are among `propext`, `Classical.choice`, `Quot.sound` | another is there |
| E6 | nanoda, strict, accepts the cut | it does not |
| E7 | Lean's kernel accepts the cut | it does not |
| E8 | Both reject the damaged copy | either accepts it, or no damaged copy can be made |

And once for the run: **E9**, the runner's memory stays above 512 MB and its disk above 2 GB, and the job ends within 90
minutes. The workflow watches every 5 seconds and stops the work if a line is crossed.

## What may be catalogued, and how

Only a piece for which E1 to E8 all held. A shelf `mathlib@lean-4.37.0-rc2`, and for each piece:

- an item for the export, and one for the cut derived from it; if the two are the same bytes, one item only (the
  catalogue refuses two records of one payload);
- level LEAN-CONFIRMED, meaning only: **this cut is a well-formed proof of the statement it holds, as Lean's kernel
  reads it**;
- checks: Lean's kernel (`lean kernel`), nanoda (`kernel`), and, as a `reported` check by the Mathlib maintainers,
  "others' check: reviewed into Mathlib by its maintainers (reported, not a shelf stone)";
- the file's authors in the item's context;
- on the results page, a "Check this step" link for each, which invites a human stone. It shows the statement and the
  source and no verdict.

None of this is a stone. The pieces are Mathlib's, the machine checks are run by the maker, and no person has checked
them for the shelf.

## Where it runs, and the fallback

On a GitHub runner, started by pushing the approved commit to the branch `run/mathlib-pieces`. It needs GitHub Actions
enabled on the repository, and the results come back as a run artifact, which GitHub gives only to a signed-in person.
If the runner cannot do it, the fallback is this PC with each step under `tools/receipt.py`; that would be a new memo,
because it installs a toolchain here.
