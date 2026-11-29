# Stage 4 step 3: the compiled builder, and where INDEX.md was unclear

**The table of differences below is superseded by erratum 1 ([INDEX-ERRATA.md](../INDEX-ERRATA.md)).**

2026-11-28, `timmy-pc-windows`. Small inputs only. No run on the real export, and
`D:\rh-index-pcs1` was not touched.

## What was built

| | |
|---|---|
| Source | `tools/index_build_c/pcs_build.c` (C, no external libraries) |
| Build | `python tools/index_build_c/build.py` |
| Compiler used | the `clang` inside the installed Lean 4.36.0 toolchain |
| Compare | `python tests/compare_builders.py` |

**Why this compiler.** `cargo` is installed but cannot link: there is no Microsoft
linker or Windows SDK. There is no `go`, no `gcc` or `clang` on PATH, and no `cl`.
Lean's toolchain ships a `clang` and the Windows link libraries, but no C headers,
so the source declares the few library functions it uses. Nothing was installed.
The code has a non-Windows branch, but it has only been built on Windows.

**How the stdin input works.** The compiled builder does not read a shelf store
itself. It reads a file, or stdin fed by `tools/shelf_cat.py`, which checks each
page. A feeder that stops early could end on a line boundary and look complete, so
pass `--expect-sha256`: if the input's SHA-256 differs, no `MANIFEST.json` is
written.

## How independent it is

In one line: the compiled builder was written from INDEX.md first, but not clean-room (that session had seen the reference builder's outer loop, not its parsing or packing). The erratum 1 changes were made later with both builders open.

The builder was written from `INDEX.md`. `tools/index_build.py` and
`tools/index_read.py` were not opened while writing it, and
`tests/test_stage4.py` was read only after it was written.

**It is not a clean-room build.** The same Claude session had earlier seen parts
of the Python code while running it: the outer `build()` function of
`index_build.py` (its loop, cleanup and `BUILD.json` record), a change to the
lookup and rebuild functions in `index_read.py`, `cost_map.py` (which names the
builder's output tables and fast paths), and the stage-4 test ledger (refusal
cases and a Euclid fingerprint prefix). The line parsing and row packing of
`index_build.py` were not among them. Someone who needs strict independence
should have the builder written by a person or session that has seen none of it.

## Result

- **13 of 13 build inputs:** all 21 index files, `MANIFEST.json` and the
  fingerprint are byte-identical. Inputs: both Lean-core samples, synthetic seeds
  7, 11 and 23, the non-canonical Euclid variant (2 exception lines), an export
  with every line kind, a meta-only export, and 4095, 4096, 4097, 8192 and 8193
  lines.
- **3 of 3 shelf page sizes** (512, 4096, 65536): identical.
- **11 of 11 refusal controls:** both refuse under the same rule.
- **Non-empty output folder:** both refuse and leave it alone.
- The builder was not changed after the first comparison run.
- **Speed was not measured.** The builder parses every line generically and is not
  optimised.

## The 5 probes where the builders differ (of 37)

All are inputs INDEX.md does not settle. None is changed here: copying the
reference would be a choice about the format, not a bug fix.

| Input | Python reference | Compiled | The gap in INDEX.md |
|---|---|---|---|
| Repeated key in an expression line | accepts | refuses R3 | R3 says "exactly the keys"; it does not mention repeats |
| Repeated key in a declaration line | accepts | refuses R3 | same |
| `1.5` inside `mdata.data` | accepts | refuses R3 | §5 defines canonical JSON for integers and strings only |
| Lone surrogate `\ud800` in a string | **crashes** (`UnicodeEncodeError`) | refuses R3 | §4.1 says "as UTF-8", which cannot hold it; no rule given |
| Byte order mark before line 0 | accepts | refuses R1 | not mentioned |

The crash is a defect in the reference whatever the wording: it should refuse
under some rule.

**Does this affect the real export's index?** It built with 0 exception lines and
no crash. That rules out a lone surrogate anywhere the reference encodes text, and
non-canonical expression, name and level lines (which includes a repeated key
there). It says nothing about repeated keys inside declaration lines.

## Every other place INDEX.md was unclear (the builders agree)

**Refusal rules (§2)**
1. Which rule covers a line that is not JSON, or not UTF-8. Used: R3, and R1 on
   line 0.
2. An empty file: R1 or R2. Used: R1. (The reference names no line here, or for a
   missing final newline, although §2 says "naming the line".)
3. The meta line's shape. Used: exactly one top-level key, `meta`; other keys
   inside it are free. `3.1` with no third part is refused.
4. A later line with a `meta` key and other keys: R1 or R3. Used: R1.
5. CRLF line endings pass R2. Every expression, name and level line then becomes
   an exception, and `source.meta` keeps the `\r`.
6. Which rule wins when a line breaks several. Used: R3, then R4, then R5.
7. A negative number where a reference belongs: R3 or R5. Used: R5. `-0` is
   accepted as 0.
8. An id too large for any field: R4 or R5. Used: R4.
9. Whether R5 also covers numbers the builder computes (row numbers and counts for
   `us`, `blob`, `const`, `rule`). The compiled builder refuses with R5; not
   tested, since it needs billions of entries.

**Fields (§3, §4)**
10. A reference equal to `NONE` (`0xFFFFFFFF`) is accepted by both. A `thm` whose
    `value` is 4294967295 would look like a declaration with no proof. A later
    format could refuse it.
11. "A string of digits" for `natVal`. Used: ASCII digits only, not empty,
    leading zeros kept as written.
12. `mdata.data` is called an object. A non-object is refused (R3).
13. "Only the fields the tables copy must be integers": other fields are not
    checked at all, so any JSON value is accepted there.
14. A limit on JSON nesting is not given. The compiled builder refuses beyond
    2000 levels; the reference's limit was not tested.

**Output (§3, §6)**
15. What happens to a non-empty output folder is not in INDEX.md (the stage-4
    tests require a refusal).
16. What a refused or interrupted build leaves behind is not stated. The compiled
    builder writes `MANIFEST.json` last, by rename, so its presence means the
    index is complete.
