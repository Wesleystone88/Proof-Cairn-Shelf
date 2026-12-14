# The RH page in plainer words: what should change and what must not, written before the build

14 December 2026, Claude Code. Memo 20261214-001 of the Noesis Hub. Branch `microscope-plain-words`, from `main` at
`6229250d43ad0e6e0d55c7bd9ff141fe442d6b01`. This file is committed and pushed before the data is rebuilt, and is not
edited afterwards. It takes up the "should" items listed in [microscope-rh-fixes2.md](microscope-rh-fixes2.md).

## What should change

**Words on the page**

1. How the boxes were chosen: the trunk's 16 steps (from the theorem, its largest region; then, inside that region,
   the largest region again while it holds at least half; the rule of [sernau-spine.md](sernau-spine.md)); that the
   twelve side branches were picked from earlier reports by Dot, an AI, not by a size rule; that of a side region
   only the head declaration is shown.
2. What a stone is: credit for a contribution that another person has checked and agrees with
   ([STONES.md](../STONES.md)).
3. Dot's text: each restatement is labelled "Quoted AI summary (technical; unverified)", with a short orientation.
   The heading "In plain words" goes. The existing heading "Dot's restatement, reported by Dot, not yet rerun" stays.
4. In chain mode the button "Expand direct dependencies" is renamed "Show what this uses, on this map". The ladder
   page keeps its button.
5. A clearer message for a visitor whose browser runs no JavaScript.

**Pins and links**

6. Links to the two restatement sheets and to Codex's two reviews point at commit `6229250` instead of `main`. So do
   the links to the machine check and the spine. The link to the stone rules stays on `main`, where the rules live.
7. The page links its pre-registrations and results. The earlier ones at `6229250`, this file at the commit that adds
   it, and this update's results page at `main`, because it is written after the build.
8. The four labels that quote Rubinstein's outline say which copy they were read from, by SHA-256 and date, what was
   there on 14 December, and on which page the same words are now.

## Already known before the build (not a prediction)

The outline has no fixed version. The copy the labels were read from on 5 December is 49 pages, 695,740 bytes,
SHA-256 `b12aadc904568f7d8c15f68b5b9d1d4a944c411eb4cd947cf031b2088802ca14`. The file fetched from the same address on
14 December is 61 pages, 780,597 bytes, SHA-256
`c08021f3f1b783434a44d60baae8232a83a571992ac28e9ea47b2723479fd7d6`. The four quoted phrases are on the linked pages
(40 and 41) of the first and not on those pages of the second; in the second they are on page 46 ("Integral forms are
long: Theorem C") and page 47 (the other three). The labels and their links are not altered.

## What must not change

Compared with `samples/proof-microscope/data/rh-main-chain.json` at `6229250`:

- the declarations, lines, routes, distances, export receipts, the walk and the side lists;
- every statement, statement note, source link and check-this-step link;
- every label's source, words, link and found flag;
- every restatement's heading, text and "from" words, Codex's verdict words and reason sentences, and the limit's text
  and source link.

The only data allowed to differ: the pinned addresses of items 6, the list of record links, the note on the four
Rubinstein labels, the new input's digest and the tool fingerprint. The ladder's data files stay byte for byte.

## Expectations

| | Expected | NOT HELD if |
|---|---|---|
| H1 | With the allowed differences removed, the new data equals the old | anything else differs |
| H2 | Two builds give identical bytes, equal to `data/` | one byte differs |
| H3 | The chain tests pass, the browser test included; the ladder tests pass | any fails or is skipped |
| H4 | The quick checks, the website copy check and the documents check pass | any fails |
| H5 | Every commit-pinned shelf address on the page names a file that commit holds; the pinned sheets equal the files the data was built from | any is missing or differs |
| H6 | Each build stays under 3 GB of sampled peak memory | a receipt shows more |

## Resources

One heavy process at a time. Every Microscope build of this update, the ones the tests make included, runs under
`tools/receipt.py`, which records wall time and sampled peak memory. It records and does not stop a process, so the
3 GB line is read from the receipts afterwards. No build starts with less than 1 GB of memory free. No Lean build, no
new export. One download so far: the outline above, kept outside the repository.
