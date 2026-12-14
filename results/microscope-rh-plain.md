# The RH page in plainer words: what happened

14 December 2026, Claude Code. Memo 20261214-001 of the Noesis Hub, branch `microscope-plain-words`. Expected
beforehand: [microscope-rh-plain-prereg.md](microscope-rh-plain-prereg.md), committed and pushed as `ddd2149` before
the data was rebuilt, and not edited since. Nothing on the live page changes until this branch is merged.

## Expectations

| | Result |
|---|---|
| H1 | **HELD.** With the allowed differences removed, the new data equals the data at `6229250`. The differences are 29 sheet addresses, 29 review addresses, the limit's review address, 2 page links, 9 record links and the note on 4 labels, with the new input's digest and the tool fingerprint |
| H2 | **HELD.** Two builds gave identical bytes, equal to `data/` |
| H3 | **HELD.** Chain tests 17/17, the browser test included; ladder tests 15/15; none skipped. The ladder's data files are unchanged |
| H4 | **HELD.** Quick checks 31/31, the website copy 4 files and 0 problems, the documents check 0 problems |
| H5 | **HELD.** Each commit-pinned shelf address names a file that commit holds, and both pinned sheets equal the files the data was built from |
| H6 | **HELD.** The highest sampled peak of the nine builds was 1.30 GB |

The tests passed on their first run. I then changed two things after looking at the screenshots (one line of the
introduction still said "plain words", and the file note on the four labels was hard to read) and ran both test files
again. Both runs passed. The full suite was not run.

## The outline changed after its labels were read

The four Rubinstein labels are four links into one file, `rh-outline.pdf`, which has no fixed version.

| Copy | Pages | Bytes | SHA-256 |
|---|---:|---:|---|
| read, 5 December | 49 | 695,740 | `b12aadc904568f7d8c15f68b5b9d1d4a944c411eb4cd947cf031b2088802ca14` |
| fetched, 14 December | 61 | 780,597 | `c08021f3f1b783434a44d60baae8232a83a571992ac28e9ea47b2723479fd7d6` |

| Words | Linked page | On that page on 14 December | Page they are on now |
|---|---:|---|---:|
| "Integral forms are long: Theorem C" | 40 | no | 46 |
| "One lift and Hecke L-values" | 41 | no | 47 |
| "The choice of twists" | 41 | no | 47 |
| "Denominators" | 41 | no | 47 |

So the four links on the live page now open a page without the quoted words. The labels and links are not altered; the
branch's page says which page the words are on in each copy. Neither copy is in the repository. "Denominators" is a
common word in the file, and page 47 is the page that also holds the two other phrases.

## Words and links

- The page says how the trunk's 16 steps were chosen, and that the twelve side branches were picked from earlier
  reports by Dot, not by a size rule. Codex's suggested wording said "we also selected"; the reports are Dot's.
- It says what a stone is, in the sense of [STONES.md](../STONES.md).
- Each restatement is labelled "Quoted AI summary (technical; unverified)". Its earlier heading stays.
- The button on this page is "Show what this uses, on this map". The ladder page's button is unchanged.
- A visitor without JavaScript is told so at the top of the page.
- The newest results link (this file) points at `main` and opens only after a merge.

## Time and memory

Every Microscope build of this update ran under `tools/receipt.py`. Free memory was checked before the data build and
before the first run of the chain tests (4.9 and 4.8 GB); **it was not checked before the later test runs**, though the
pre-registration says no build starts with less than 1 GB free. The receipt tool records a peak and stops nothing, so the 3 GB line was read from the receipts afterwards.

| Receipt | Build | Exit | Wall time | Sampled peak |
|---|---|---:|---:|---:|
| [rh-chain-data](microscope-rh-plain-receipts/rh-chain-data.receipt.json) | the data in `data/` | 0 | 120 s | 1.30 GB |
| [rh-chain-test-1](microscope-rh-plain-receipts/rh-chain-test-1.receipt.json) | a build inside the chain tests | 0 | 80 s | 1.30 GB |
| [rh-chain-test-2](microscope-rh-plain-receipts/rh-chain-test-2.receipt.json) | a build inside the chain tests | 0 | 76 s | 1.30 GB |
| [ladder-test-1](microscope-rh-plain-receipts/ladder-test-1.receipt.json) | a ladder build inside the ladder tests | 0 | 36 s | 0.24 GB |
| [ladder-test-2](microscope-rh-plain-receipts/ladder-test-2.receipt.json) | a ladder build inside the ladder tests | 0 | 36 s | 0.24 GB |
| [rh-chain-test-3](microscope-rh-plain-receipts/rh-chain-test-3.receipt.json) | a build inside the chain tests | 0 | 78 s | 1.30 GB |
| [rh-chain-test-4](microscope-rh-plain-receipts/rh-chain-test-4.receipt.json) | a build inside the chain tests | 0 | 77 s | 1.30 GB |
| [ladder-test-3](microscope-rh-plain-receipts/ladder-test-3.receipt.json) | a ladder build inside the ladder tests | 0 | 36 s | 0.24 GB |
| [ladder-test-4](microscope-rh-plain-receipts/ladder-test-4.receipt.json) | a ladder build inside the ladder tests | 0 | 32 s | 0.24 GB |

**The earlier builds.** The first build of 8 December has one receipt
([microscope-rh.receipt.json](microscope-rh.receipt.json): 113 s, 1.3 GB). The builds made for the two rounds of fixes on
9 December, and those the tests made, have no record of time or memory. Whether they stayed within the limits is not known.

## Not done

- A source-only entry (nothing shown until the visitor has written their own reading) is not built.
- Nobody has opened a "Check this step" link on GitHub and looked at the filled form.
