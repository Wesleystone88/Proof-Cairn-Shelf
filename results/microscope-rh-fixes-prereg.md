# Pre-registration: two fixes to the Microscope's RH page

9 December 2026, Claude Code, for hub memo 20261208-010. Written, committed and pushed before the chain data is
rebuilt and before any test runs on the fixes. Not edited afterwards. The first build and its pre-registration are
`results/microscope-rh-prereg.md` and `results/microscope-rh.md`; they stay as they are.

## What changes

1. **Its own issue template.** `.github/ISSUE_TEMPLATE/step-check.md` is new; `stone-1.md` is untouched. "Check this
   step" now opens that template. The issue asks what the step states, whether it follows from the declarations it
   uses, and what the visitor opened or ran. It carries the name, the pin and the statement, and none of our labels,
   Dot's words or Codex's verdicts.
2. **Codex's reason beside its verdict.** Each of the 29 restatements shows one sentence of Codex's own text, copied
   unchanged, with a link to the review at the row it came from. The two reviews are copied unchanged into
   `results/codex-reviews/` (so the link has something to open). The sentence is picked by one rule, written in
   `samples/proof-microscope/codex_verdicts.py`: for "matches with a difference", the first sentence that says what
   the statement leaves out or changes; for "matches", the first sentence that says what the header states. The
   words are Codex's; the choice of sentence is ours.

## Inputs, fixed now

| Input | Pin |
|---|---|
| Index, export, sources, module list | as in `results/microscope-rh-prereg.md` |
| Codex review C30, now `results/codex-reviews/C30.md` | sha256 `45f0d4f79001996635bece0a5f0c7f4f585931985011af47f471a2831df2ab1e` (the same bytes as before) |
| Codex review C37, now `results/codex-reviews/C37-atlas-review.md` | sha256 `7f16b2fadfe1005ff39e0a51fe590de5d1856711707ed7a29b40954997cb1a72` (the same bytes) |

## Expected, and how each would fail

| | Expected | Fails if |
|---|---|---|
| F1 | Every one of the 47 "check this step" links is on `https://github.com/Wesleystone88/Proof-Cairn-Shelf/issues/new`, names `template=step-check.md`, has exactly the keys template, title and body, and is under 8,000 characters | any link is not, or is longer |
| F2 | No link's body holds a label, a restatement, a Codex verdict or a Codex reason | any does |
| F3 | The 29 reasons are each a sentence of the review they point to, found at the row named by the link's line number, and the copies in `results/codex-reviews/` have the sha256 above | any is not, or a hash differs |
| F4 | Nodes, edges, hops, routes, statements and receipts in the rebuilt data are identical to the data built on 8 December (`64bb09a`). Only the check links, the new `codex_reason` and `codex_url` fields, the input and tool fingerprints may differ | any other field differs |
| F5 | Building twice gives identical bytes | one byte differs |
| F6 | The Microscope tests (ladder and chain) and the 30 quick checks pass; the page loads in a browser with no script error and shows a reason and a link for a restatement | any fails |

No expectation about whether GitHub fills in the template from the link; the issue link has not been tried on GitHub.
Timmy will try one by hand.
