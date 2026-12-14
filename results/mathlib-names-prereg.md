# Mathlib on the shelves, names only: what is expected, written before the build

14 December 2026, Claude Code. Memo 20261214-002 of the Noesis Hub. Branch `catalog-mathlib-names`, from `main` at
`6229250d43ad0e6e0d55c7bd9ff141fe442d6b01`. This file is committed and pushed before the shelf is built and before
the list is compared with Mathlib's own files, and is not edited afterwards.

## The source

- `https://leanprover-community.github.io/mathlib4_docs/declarations/declaration-data.bmp`, the data file of Mathlib's
  documentation site (doc-gen4). Despite its name it is JSON.
- Fetched 14 December 2026 at 14:32:54 UTC; the server's `Last-Modified` was 14 December 00:43:29 UTC. 70,167,383 bytes,
  SHA-256 `a36e53b9969af74d3f0b56de6e8b02977a7af5f3a67f776154a54452274af665`.
- The address has no fixed version: the site is rebuilt. Our copy is kept outside the repository.
- The file names no commit. The module pages of the same site link their source at
  `8c740df8d725e8bfa3274974892f27f0d4e6b6cf`. So the pin rests on H1 to H3 below.

## Already seen (not predictions)

Read from the file before this was written: 442,243 declarations in all; 334,977 whose page is under `Mathlib/`, in
8,622 modules; 8,781 module names beginning `Mathlib` in the file's module table; 32 distinct names in the second place
of those modules' paths. One module page (`Mathlib/NumberTheory/ADEInequality.html`) was opened; its 28 source links
all give the commit above.

## What will be built

`shelves/mathlib-names@8c740df8d725/`: a shelf record, one list per section (`Mathlib.<name>`, the second part of the
module path) as a gzip file of `module, declaration name, kind`, and one catalogue item per list. Every item says
"listed by name only: no export, no fingerprint, no check". The digest the catalogue holds for a list is the digest of
that list file, not a fingerprint of any mathematics. The names were made elsewhere, so the items are marked brought
in: nobody's stone.

The list is what the documentation site publishes. It is not every constant of Mathlib: private and many generated
names are not on that site.

## Expectations

| | Expected | NOT HELD if |
|---|---|---|
| H1 | The `Mathlib` modules in the data are exactly the `.lean` files of Mathlib at `8c740df8` (`Mathlib.lean` and those under `Mathlib/`) | a module or a file is on one side only |
| H2 | `lean-toolchain` at that commit is `leanprover/lean4:v4.37.0-rc2`, the Lean version the site's front page names | it differs |
| H3 | 20 module pages, spread evenly over the sorted module list, link their source at that commit and no other | one does not |
| H4 | The shelf builds byte-identically twice | one byte differs |
| H5 | The 32 lists hold 334,977 declarations, each name once | the count differs or a name is twice |
| H6 | The existing catalogue tests pass with the new ones, `catalog.py check` prints OK for the 32 lists and nothing CORRUPT, and the quick checks pass | any fails |

If H1, H2 or H3 is NOT HELD the pin is not established, and the shelf is not to be merged.

## Resources

No export, no Lean build. One download done (above, under the 1 GB line), a few dozen small pages for H3, and Mathlib's
file list and `lean-toolchain` at that one commit from GitHub for H1 and H2.
