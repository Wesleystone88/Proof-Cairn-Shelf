# Errata for pcs-index/1

[INDEX.md](INDEX.md) is frozen and is not edited. This file settles cases it left open.
A builder of `pcs-index/1` follows INDEX.md **and** these errata.

## Erratum 1 (2026-11-28): five open cases, all refusals

Found by building a second builder from INDEX.md
([results/stage4-compiled-notes.md](results/stage4-compiled-notes.md)).

| Input | Refused under |
|---|---|
| A repeated key in any JSON object, at any depth, on any line | R3 |
| A non-integer number anywhere (a number written with a fraction or an exponent, such as `1.5` in `mdata.data` or `1e3`) | R3 |
| A byte order mark (bytes `EF BB BF`) at the start of the export | R1 |
| A lone surrogate in a string, as a value or as a key (`\ud800` with no partner) | R3 |
| A reference equal to `0xFFFFFFFF`, the `NONE` marker | R5 |

How to read them:

- The three R3 cases are R3 on **every** line, line 0 and declaration lines included, and
  also in fields no table copies.
- The same three bytes at the start of a **later** line are refused under R3 (the line is not
  JSON). `U+FEFF` inside a string is ordinary text.
- A **reference** is a number that a table copies and that names an expression, name or level:
  `sort`; `const` `name` and `us`; `app` `fn` and `arg`; `lam` and `forallE` `type`, `body` and
  `name`; `letE` `type`, `value`, `body` and `name`; `proj` `typeName` and `struct`; `mdata`
  `expr`; a name's `pre`; a level's `succ`, `max`, `imax` and `param`; a declaration's, type's,
  constructor's or recursor's `name` and `type`; a declaration's `value`; a rule's `ctor` and
  `rhs`.
- `bvar`, `proj.idx`, `nfields` and a numeric name part are numbers, not references, so
  `0xFFFFFFFF` stays valid there.
- Fields that no table copies (`all`, `levelParams`, `induct` and so on) are not checked for
  `0xFFFFFFFF`. They stay as they are in `decl.dat`.

Nothing about the bytes of an accepted index changes, so the format name stays `pcs-index/1`.

## Why the stage-4 real result is unaffected

The result is [results/stage4-real.md](results/stage4-real.md), index fingerprint
`5a4ed377f562862271d3628ad5d7ac5f7b1e7c9e2d22821e25efca322f59fc54`. Erratum 1 only adds
refusals, so the result stands if the export has none of the five cases.

**What the run itself shows**

- **0 exception lines.** Every expression, name and level line equals its canonical form.
  That rules out a repeated key or a byte order mark on those lines.
- **No crash.** The reference builder encodes every name part, `strVal` and `mdata.data` as
  UTF-8, so none of them holds a lone surrogate.

**What it does not show.** Declaration lines are never exception lines, line 0 is stored as it
is, and `1.5` inside `mdata.data` is already canonical. So these were checked directly in the
real index (2026-11-28, read-only; each file used matched `MANIFEST.json`):

- all 1,468,418 declaration lines (`decl.dat`) and line 0 (`header.json`): no repeated key, no
  non-integer number, no byte order mark, no lone surrogate;
- `mdata.data` blobs: no blob begins with `{`, so the export has no `mdata` expression.

**The `NONE` marker.** From the index's counts, the largest ids are:

| Kind | Rows or count in `header.json` | Largest id | `NONE` |
|---|---|---|---|
| expression | 1,065,214,335 | 1,065,214,334 | 4,294,967,295 |
| name | 14,065,151 (with row 0) | 14,065,150 | |
| level | 21,605 (with row 0) | 21,604 | |

Counts bound the ids, not the references, because a builder does not check that a reference
points at a defined id. Stage 3b checked that on this export: **0 forward references** of any
kind ([results/stage3b-order.md](results/stage3b-order.md)). So every reference is at most the
largest id of its kind, far below `0xFFFFFFFF`.

The builders that follow this erratum have not been run on the real export.
