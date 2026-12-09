# Pre-registration: the Proof Microscope on the main chain of the readable edition

8 December 2026, Claude Code, for hub memo 20261208-008. Written, committed and pushed before the readable index is
opened and before any data is built. Not edited afterwards.

## Inputs, fixed now

| Input | Pin |
|---|---|
| Index of the readable edition, `D:\sernau-export\index` | fingerprint `d852456763f84224e2d684570f1bfeb7da29425340ec4194a4393bb74197c8b9` |
| Its export, `D:\sernau-export\grh.ndjson` | sha256 `a28b40e7e90aa8477b01294d0afce119d1756d42b582c17a009f85694493396e` |
| Sources, `lsernau/grh-lean`, folder `grh/` | commit `72fead102f663d5c7a407964a13dc0cf9d977207` |
| Module of each constant, `D:\sernau-spine\sernau-modules.tsv` | sha256 `b696884947a57cff83cbf079b05a2dd951914bc05c6e9b3a4d079add50bd1739` |
| `results/atlas-statements.json` | sha256 `0ed9efd4a46c2608d9fdc7462c245be6288bf10478f61cb05d45db499b62ed72` |
| `results/heavy-branch-labels.json` | sha256 `80b3a3f1a7ab05eb588835f344947c708ddc1d147ebf31e0a611e64c105e52ec` |
| `results/heavy-branch-statements.md` | sha256 `4c4ed15e8580d0f4d446d14b26833085a202c5cc9df29d9126ffbc40f4afd112` |
| Codex review C30 (11 verdicts; not in this repository) | sha256 `45f0d4f79001996635bece0a5f0c7f4f585931985011af47f471a2831df2ab1e` |
| Codex review C37 (18 verdicts; not in this repository) | sha256 `7f16b2fadfe1005ff39e0a51fe590de5d1856711707ed7a29b40954997cb1a72` |
| The 28 roots, `samples/proof-microscope/rh-roots.tsv` | committed with this file |

The roots are the 28 nodes of `results/atlas-statements.md`. The first 16 are the trunk of `results/sernau-spine.md`,
from `riemannHypothesis` down to `exists_padicRep_of_pel`, the PEL cohomology endpoint. The other 12 are the atlas's
side nodes.

## What the data will hold

- The 28 roots, and the declarations in between: those on one shortest route from `riemannHypothesis` to each root,
  as `tools/path_find.py` and `path_find_readable.py` find it. No other declaration.
- Every direct use between two of those declarations, each with a witness and receipts. Hops and routes as in the
  data contract.
- **Not** in it: the members of any region (a side node appears as its head, with the region size quoted from the
  committed results), reading lists behind statements, expression rows, and proof moves.
- The ladder data and its format stay as they are, apart from the rebuild. Anything new the chain needs is an
  optional field, written into `DATA-CONTRACT.md`.

## Captions

- Statement: the source's own text with a link to its lines at the pin, for every root, and for an in-between
  declaration where the statement reader finds it. Otherwise the page says no statement was copied.
- Labels: as in `results/heavy-branch-labels.md`, each with its source and its pin.
- Restatements: Dot's, verbatim, from the two statement sheets, headed "Dot's restatement, reported by Dot, not yet
  rerun", with Codex's verdict word where one exists. No caption is presented as checked mathematics.
- "Check this step" on every node: a new GitHub issue from `.github/ISSUE_TEMPLATE/stone-1.md`, filled with the
  node's name, the pin and the statement, and with none of the restatements or verdicts. If the whole link would be
  longer than 7,500 characters, the statement is left out and the issue links to its lines instead.

## Expected, and how each would fail

| | Expected | Fails if |
|---|---|---|
| P1 | Each of the 28 roots is a declaration of that full name in the index, and `riemannHypothesis` reaches it | any one is missing or unreached |
| P2 | Each root's shortest route passes through the immediate dominator listed for it in `rh-roots.tsv` | any route misses it |
| P3 | Building the chain data twice gives identical bytes | one byte differs |
| P4 | Each root's statement in the data is the text at the linked lines of the pinned source | any root's text differs |
| P5 | Every receipt's SHA-256 is that line of the export | any receipt differs |
| P6 | The Microscope tests pass on the rebuilt ladder data and on the chain data | any test fails |

No expectation about how many in-between declarations there will be, or about time and memory.

## Resources

One heavy process at a time. Each build runs under `tools/receipt.py`, which records wall time and sampled peak
memory. If the sampled peak passes 3 GB, or the PC has less than 1 GB of memory free, the build is stopped and the
memo's result says so. No Lean build, no new export, no download.
