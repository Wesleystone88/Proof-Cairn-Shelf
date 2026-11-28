# The stage 4 index: exact byte layout (pcs-index/1)

**Status: written 2026-11-27 before the builders. Two clarifications were added while
writing the first one: the exact declaration keys in §4.4, and which lines can be exceptions in §5.
The layout itself was not changed. Frozen from its first commit.**
`tests/test_stage4.py` checks this file's SHA-256, so any later change needs a new format
name (`pcs-index/2`), not an edit.

This is step 1 of [STAGE4.md](STAGE4.md) §7: the layout that two independently written
builders must both produce, byte for byte, from the same export.

## 1. What the index is for

Stage 3 read 61 GB of text for every batch of questions. The index reads it **once** and
stores it as tables of numbers, where expression 12,345 is simply row 12,345. Questions are
then answered from the tables.

Three rules shape the layout:

1. **Keep every link.** Every child, every constant, every name and every declaration root is
   kept, so later work (the reductor, the atlas, receipts) never needs a second reading of the
   text.
2. **Lossless.** The index holds enough to **rebuild the export byte for byte**. That gives
   one strong whole-file check: rebuild the text from the index and compare its SHA-256 with
   the export's. If they match, nothing was lost or changed.
3. **A function of the export only.** No dates, machine names, tool names or build order
   inside the index. Two builders, run anywhere, must write identical bytes. Build details go
   in a separate `BUILD.json` that is not part of the index.

## 2. Input

A lean4export **3.1.x** ndjson export, read from a file or from a shelf page table (pages
checked against their fingerprints as they are read).

The builder **refuses** the input, naming the line, if any of these fail:

| | Rule |
|---|---|
| R1 | Line 0 is the `meta` line, its `format.version` starts with `3.1.`, and no other line is a `meta` line. |
| R2 | Every line ends with `\n` (including the last) and no line is empty. |
| R3 | Every other line is exactly one of: an expression (`ie`), a name (`in`), a level (`il`), or a declaration (`thm`, `def`, `opaque`, `axiom`, `quot`, `inductive`), with exactly the keys listed in §4. Anything else is refused, not skipped. |
| R4 | Ids are dense and ascending in file order: expressions 0, 1, 2, …; names 1, 2, …; levels 1, 2, … (Stage 3b showed the real export has this.) |
| R5 | Every number fits its field (§3). There are fewer than 2³² lines. |

The builder does **not** check that references point to ids defined earlier. Stage 3b
checked that for the real export (0 forward references), and the index stores references as
they are.

Lean4export's own example file (`fixtures/lean4export-example/`) is format **3.0.0**, whose
declaration lines are shaped differently. It is used as a **refusal control** (R1), not as a
build input. STAGE4.md's "Lean-core exports" are the two samples built on Lean core alone:
`samples/translator/euclid-cone.ndjson` and `two_plus_three.ndjson`.

## 3. Files

An index is a folder with exactly these files, plus `BUILD.json`, which is not part of the
index. All numbers are **little-endian, unsigned, no
padding**. Row formats are written in Python `struct` notation: `B` = 1 byte, `I` = 4 bytes,
`Q` = 8 bytes. `NONE` = `0xFFFFFFFF`.

A **string column** `X` is two files: `X.off` holds `count + 1` `Q` offsets (the first is 0,
and string *k* is bytes `off[k]` to `off[k+1]` of `X.dat`), and `X.dat` holds the bytes.

| File | Rows | Row format | Contents |
|---|---|---|---|
| `header.json` | | canonical JSON | §6 |
| `expr.rows` | one per expression id, from 0 | `<BIII` (13 bytes): `code, a, b, c` | §4.1 |
| `let.rows` | one per `letE`, in expression id order | `<II` (8): `body, name` | |
| `us.u32` | | `<I` | level-list entries of `const` expressions, in expression id order |
| `blob.off`, `blob.dat` | one per `mdata`, `natVal` or `strVal`, in expression id order | string column | §4.1 |
| `name.rows` | one per name id, from 0 | `<BIQ` (13): `kind, pre, num` | §4.2 |
| `name.off`, `name.dat` | one per name id, from 0 | string column | the name's string part (empty for row 0 and numeric parts) |
| `name.line` | one per name id, from 0 | `<I` | line number of the name's line (`NONE` for row 0) |
| `level.rows` | one per level id, from 0 | `<BII` (9): `kind, a, b` | §4.3 |
| `level.line` | one per level id, from 0 | `<I` | line number (`NONE` for row 0) |
| `decl.rows` | one per declaration line, in file order | `<BIIIIII` (25): `kind, name, type, value, line, first_const, first_rule` | §4.4 |
| `decl.off`, `decl.dat` | one per declaration | string column | the declaration line itself, exactly as in the export, without its `\n` |
| `const.rows` | one per constant the export defines | `<IIBI` (13): `name, decl, role, type` | §4.4 |
| `rule.rows` | one per recursor rule | `<IIII` (16): `rec, ctor, nfields, rhs` | §4.4 |
| `linepos.u64` | `ceil(L / 4096) + 1` | `<Q` | byte offset of lines 0, 4096, 8192, …, then the export's total length |
| `exc.line` | one per exception line, ascending | `<I` | §5 |
| `exc.off`, `exc.dat` | one per exception line | string column | the exception line's exact bytes, without `\n` |
| `MANIFEST.json` | | canonical JSON | §6 |

Line numbers count from 0 (the `meta` line). Every file is always present, even when empty.

### 4.1 Expressions

`code` = kind + 16 × flags. `a`, `b`, `c` are 0 where not used.

| kind | Export key | a | b | c | flags |
|---|---|---|---|---|---|
| 0 | `bvar` | index | | | |
| 1 | `sort` | level | | | |
| 2 | `const` | name | start in `us.u32` | number of levels | |
| 3 | `app` | `fn` | `arg` | | |
| 4 | `lam` | `type` | `body` | binder `name` | binderInfo |
| 5 | `forallE` | `type` | `body` | binder `name` | binderInfo |
| 6 | `letE` | `type` | `value` | row in `let.rows` | 1 if `nondep` is true |
| 7 | `proj` | `typeName` | `idx` | `struct` | |
| 8 | `mdata` | `expr` | blob number | | |
| 9 | `natVal` | blob number | | | |
| 10 | `strVal` | blob number | | | |

binderInfo: 0 `default`, 1 `implicit`, 2 `strictImplicit`, 3 `instImplicit`.

Blobs, numbered from 0 in expression id order: for `mdata`, the canonical JSON text of its
`data` object; for `natVal`, the digits; for `strVal`, the string as UTF-8.

Exact keys: `bvar` and `sort` take a number. `const` takes `name`, `us`. `app` takes `arg`, `fn`.
`lam` and `forallE` take `binderInfo`, `body`, `name`, `type`. `letE` takes `body`, `name`,
`nondep`, `type`, `value`. `proj` takes `idx`, `struct`, `typeName`. `mdata` takes `data`,
`expr`. `natVal` takes a string of digits, and `strVal` takes a string. Every expression line
also has `ie`.

### 4.2 Names

Row 0 is the anonymous name: `kind 0, pre 0, num 0`. Then `kind 1` is a string part
(`{"in":i,"str":{"pre":p,"str":s}}`), with `s` in `name.dat`. `kind 2` is a numeric part
(`{"in":i,"num":{"i":n,"pre":p}}`), with `n` in `num`.

### 4.3 Levels

Row 0 is level zero: `kind 0`. Then `kind 1` is `succ` (a), `kind 2` is `max` (a, b), `kind 3`
is `imax` (a, b), and `kind 4` is `param` (a = name id). The export writes `max` and `imax` as
two-element lists.

### 4.4 Declarations, constants and rules

`decl.rows` kind: 0 `thm`, 1 `def`, 2 `opaque`, 3 `axiom`, 4 `quot`, 5 `inductive`.

- For kinds 0–4: `name`, `type` (the statement root) and `value` (the proof root; `NONE` for
  `axiom` and `quot`) are copied from the declaration.
- For an `inductive` block: `name` and `type` are its **first type's**, and `value` is
  `NONE`. That's the same naming rule as stage 3.
- `line` is the declaration's line number.
- `first_const` and `first_rule` are the declaration's first rows in `const.rows` and
  `rule.rows`. Its rows run up to the next declaration's first rows, or the end.

`const.rows` lists every constant a declaration line defines, in file order:
- one row (`role 0`) for each `thm`, `def`, `opaque`, `axiom` and `quot`;
- for an `inductive` block, one row per type (`role 1`), then per constructor (`role 2`),
  then per recursor (`role 3`), each in the order the line lists them.

`type` is that constant's own type. So an inductive block's statement roots are the `type`s of
all its `const.rows`.

`rule.rows` lists each recursor's rules, in order: `rec` is the recursor's row in
`const.rows`, then `ctor`, `nfields` and `rhs`. An inductive block's proof roots are the
`rhs` of all its rules.

Everything else in a declaration line (`levelParams`, `all`, `hints`, `safety`, `isUnsafe`,
`isRec`, and so on) is kept in `decl.dat`, the exact line.

Exact keys (R3):

| Object | Keys |
|---|---|
| `thm` | `all, levelParams, name, type, value` |
| `def` | `all, hints, levelParams, name, safety, type, value` |
| `opaque` | `all, isUnsafe, levelParams, name, type, value` |
| `axiom` | `isUnsafe, levelParams, name, type` |
| `quot` | `kind, levelParams, name, type` |
| `inductive` | `ctors, recs, types` (each a list; `types` not empty) |
| a type | `all, ctors, isRec, isReflexive, isUnsafe, levelParams, name, numIndices, numNested, numParams, type` |
| a constructor | `cidx, induct, isUnsafe, levelParams, name, numFields, numParams, type` |
| a recursor | `all, isUnsafe, k, levelParams, name, numIndices, numMinors, numMotives, numParams, rules, type` |
| a rule | `ctor, nfields, rhs` |

Only the fields the tables copy (names, types, values, rule fields) must be integers. The rest
are kept as they are in `decl.dat`.

## 5. Rebuilding the export (the decoder's contract)

Walk line numbers 0 to L − 1:

- **Line 0** is `header.json`'s `meta` text.
- **Name, level and declaration lines** sit at the line numbers their tables record.
- **Every other line is an expression,** taking ids 0, 1, 2, … in order.

Each line is written as the **canonical JSON** of its object, followed by `\n`. A
declaration line is its exact bytes from `decl.dat`. Canonical JSON here means:
- keys sorted by Unicode code point, no spaces (`,` and `:` only);
- integers in plain decimal;
- strings with non-ASCII written as itself;
- inside strings, only these are escaped: `"` → `\"`, `\` → `\\`, the five short forms
  `\b \f \n \r \t`, and every other character below U+0020 as `\u00xx` with lowercase hex.

That's exactly what Python's `json.dumps(obj, sort_keys=True, separators=(",", ":"),
ensure_ascii=False)` writes.

**Exceptions.** If an expression, name or level line in the export is *not* byte-identical
to the canonical JSON of its own content (for example, if the exporter escaped a character
differently), the builder records that line's number in `exc.line` and its exact bytes in
`exc.dat`, and the decoder writes those bytes instead. The line is still parsed into its
table as usual. So the index is exact even then, and the count of exceptions shows how often
the export differs from canonical JSON. Every line of every sample export checked so far is
canonical.

**Where each line is.** An expression's line number follows from the others: line numbers not
used by the meta, name, level or declaration lines belong to expressions, in id order. A
line's byte offset is `linepos.u64[k // 4096]` plus the lengths of the rebuilt lines
`4096 × (k // 4096)` to `k − 1`. So receipts (offset, length, line SHA-256) can be made from
the index alone.

## 6. header.json and MANIFEST.json

`header.json`, canonical JSON:

```json
{"counts":{"blob":…,"const":…,"decl":…,"exc":…,"expr":…,"let":…,"level":…,"name":…,"rule":…,"us":…},
 "format":"pcs-index/1",
 "linepos_step":4096,
 "source":{"bytes":…,"lines":…,"meta":"<line 0, exactly>","sha256":"<export sha256>"}}
```

(Shown wrapped; the file is one line with no trailing newline.)

- `counts.name` and `counts.level` count rows *including* row 0.
- Every other count is the number of rows or entries in its file.
- `source.sha256` is the SHA-256 of the whole export, computed by the builder while reading.

`MANIFEST.json`, canonical JSON, no trailing newline:
`{"files":{"<file>":{"bytes":n,"sha256":"<hex>"},…},"format":"pcs-index/1"}`. It lists every
file in §3 except itself.

**The index's fingerprint is the SHA-256 of `MANIFEST.json`.** Two builders agree when their
fingerprints are equal.

## 7. Size on the real export

These follow from stage 3's and stage 3b's counts (1,065,214,335 expressions, 14,065,150
names, 21,604 levels, 1,468,418 declarations, 1,080,769,508 lines). They are the
fixed-size files' exact expected sizes:

| File | Bytes |
|---|---|
| `expr.rows` | 13,847,786,355 |
| `name.rows` | 182,846,963 |
| `name.off` | 112,521,216 |
| `name.line` | 56,260,604 |
| `level.rows` | 194,445 |
| `level.line` | 86,420 |
| `decl.rows` | 36,710,450 |
| `decl.off` | 11,747,352 |
| `linepos.u64` | 2,110,888 |
| **Together** | **14,250,264,693** (about 14.3 GB) |

The rest (`name.dat`, `decl.dat`, blobs, `us.u32`, `let.rows`, `const.rows`, `rule.rows`)
depends on content and will be measured. The whole-file check on the real export is: the
rebuilt text's SHA-256 equals
`5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e`.

## 8. What is deliberately left out

- **Which source file a declaration came from.** The export doesn't record it (STAGE4.md §6).
- **Any check of meaning.** The index is a faithful copy in a faster shape. It says nothing
  about whether the proof is right; that is Lean's job.
- **Compression.** The shelf already compresses pages. The index's own files can be stored as
  shelf pages like any payload; that changes how they are kept, not their bytes.
