# Mathlib on the shelves, names only: what happened

14 December 2026, Claude Code. Memo 20261214-002 of the Noesis Hub, branch `catalog-mathlib-names`. Expected beforehand:
[mathlib-names-prereg.md](mathlib-names-prereg.md), committed and pushed as `3fa6de3` before the shelf was built and
before the list was compared with Mathlib's files, and not edited since.

**Listed by name only: no export, no fingerprint, no check.**

The shelf `mathlib-names@8c740df8d725` holds **334,977 declaration names in 8,622 modules, in 32 sections**. It is in
[CATALOG.md](../CATALOG.md), with the lists under [shelves/](../shelves/mathlib-names@8c740df8d725/README.md).

## Expectations

| | Result |
|---|---|
| H1 | **HELD.** 8,781 `Mathlib` modules in the data, 8,781 `.lean` files at the commit, none on one side only |
| H2 | **HELD.** `lean-toolchain` at the commit is `leanprover/lean4:v4.37.0-rc2` |
| H3 | **HELD.** 20 of 20 module pages link their source at `8c740df8` and no other commit |
| H4 | **HELD.** Two builds gave identical folders |
| H5 | **HELD.** The 32 lists hold 334,977 rows and 334,977 distinct names |
| H6 | **HELD.** Catalogue tests 16/16 and the new builder's 5/5; `catalog.py check` printed OK for all 48 items; quick checks 32/32. The full suite was not run |

The checks behind H1 to H3 are recorded in [mathlib-names-source-check.json](mathlib-names-source-check.json). The
commit was made 13 December 2026 at 22:49:16 UTC, two hours before the data file was published.

## How far the pin reaches

The data file names no commit. H1 shows that its module list is that commit's file list, and H3 that pages published
the same day link to that commit. A commit that changed declarations without adding or removing a file would also pass
H1, so the names rest on the site's own links, not on a build of ours. Nothing was built from Mathlib.

The file's address has no fixed version. Our copy (SHA-256 `a36e53b9969af74d3f0b56de6e8b02977a7af5f3a67f776154a54452274af665`,
70,167,383 bytes) is on one PC. The lists in the repository are what anyone else can read; they cannot be rebuilt from
the site once it moves on.

## What changed in the catalogue

- A new item kind, `names`. It must say the sentence above, is marked brought in (nobody's stone), takes no check and
  reads SINGLE-RUN. `CATALOG.md` shows no fingerprint for it, only the digest of its list file.
- A shelf may be named `name@<commit>`, and then its source must give the whole commit.
- [tools/mathlib_names.py](../tools/mathlib_names.py) builds the shelf. The tests were written first and failed before
  the change.
- The contributor's cairn now lists the 32 sections under "Brought in from elsewhere, not a stone".

The build took 2.8 s with a sampled peak of 664 MB ([receipt](mathlib-names.receipt.json)).

## Counts

| Kind | Declarations |
|---|---:|
| theorem | 249,037 |
| def | 45,242 |
| instance | 31,448 |
| ctor | 4,817 |
| class | 2,040 |
| structure | 1,722 |
| opaque | 344 |
| inductive | 327 |

| Section | Declarations | Modules | List file, bytes |
|---|---:|---:|---:|
| `Mathlib.Algebra` | 60,607 | 1,408 | 341,228 |
| `Mathlib.CategoryTheory` | 44,871 | 1,137 | 276,943 |
| `Mathlib.Analysis` | 31,254 | 824 | 190,800 |
| `Mathlib.Topology` | 30,277 | 705 | 189,054 |
| `Mathlib.Data` | 22,835 | 571 | 127,110 |
| `Mathlib.Order` | 21,250 | 339 | 112,880 |
| `Mathlib.RingTheory` | 20,564 | 734 | 142,471 |
| `Mathlib.LinearAlgebra` | 13,825 | 393 | 89,284 |
| `Mathlib.MeasureTheory` | 13,490 | 340 | 86,223 |
| `Mathlib.GroupTheory` | 10,110 | 178 | 59,649 |
| `Mathlib.Combinatorics` | 8,636 | 189 | 55,405 |
| `Mathlib.NumberTheory` | 7,590 | 256 | 54,619 |
| `Mathlib.Geometry` | 6,980 | 172 | 44,956 |
| `Mathlib.Tactic` | 6,261 | 402 | 43,549 |
| `Mathlib.AlgebraicGeometry` | 6,240 | 141 | 43,643 |
| `Mathlib.AlgebraicTopology` | 5,260 | 167 | 34,729 |
| `Mathlib.Probability` | 4,378 | 140 | 27,391 |
| `Mathlib.SetTheory` | 3,282 | 56 | 18,432 |
| `Mathlib.FieldTheory` | 3,109 | 87 | 21,465 |
| `Mathlib.Basic` | 2,944 | 52 | 16,058 |
| `Mathlib.Logic` | 2,435 | 47 | 13,554 |
| `Mathlib.RepresentationTheory` | 2,272 | 46 | 14,540 |
| `Mathlib.Computability` | 1,854 | 29 | 10,432 |
| `Mathlib.ModelTheory` | 1,775 | 34 | 11,498 |
| `Mathlib.Dynamics` | 1,051 | 38 | 7,288 |
| `Mathlib.Control` | 616 | 25 | 3,541 |
| `Mathlib.Condensed` | 418 | 32 | 3,438 |
| `Mathlib.Util` | 299 | 32 | 2,617 |
| `Mathlib.Lean` | 284 | 35 | 2,597 |
| `Mathlib.InformationTheory` | 171 | 9 | 1,337 |
| `Mathlib.Testing` | 36 | 3 | 376 |
| `Mathlib.Init` | 3 | 1 | 95 |
| **All** | **334,977** | **8,622** | **2,047,202** |

The list is what the documentation site publishes, not every constant of the library: private and many generated names
are not there.

## Not done

Fingerprints and kernel checks need an export of Mathlib, which needs Timmy's yes (download Mathlib's prebuilt files
and run the exporter).
