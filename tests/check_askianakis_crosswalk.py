#!/usr/bin/env python3
"""tools/askianakis_crosswalk.py: turning a file-and-line anchor into a declaration name, on a hand-made
Lean file (nested namespaces, `_root_`, `private`, a line inside a proof), and reading the links of a tiny
hand-made PDF.

    python -I tests/check_askianakis_crosswalk.py
"""
import os
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "tools"))
failures = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        failures.append(what)


LEAN = '''import Mathlib                                                  -- 1
                                                                -- 2
/- a block comment mentioning theorem fake : True               -- 3
   /- nested -/ namespace NotReal -/                            -- 4
namespace Outer                                                 -- 5
section Calculations                                            -- 6
namespace Inner.Deep                                            -- 7
                                                                -- 8
/-- A doc comment before the theorem. -/                        -- 9
@[simp]                                                         -- 10
theorem first (n : Nat) : n = n := by                           -- 11
  have h : "namespace Bogus" = "namespace Bogus" := rfl         -- 12
  rfl                                                           -- 13
                                                                -- 14
private lemma hidden' : True := trivial                         -- 15
                                                                -- 16
theorem _root_.Elsewhere.moved : True :=                        -- 17
  trivial                                                       -- 18
                                                                -- 19
open Classical in                                               -- 20
noncomputable def chosen.{u} : Nat :=                           -- 21
  0                                                             -- 22
                                                                -- 23
end Inner.Deep                                                  -- 24
end Calculations                                                -- 25
                                                                -- 26
structure Pair where                                            -- 27
  left : Nat                                                    -- 28
                                                                -- 29
instance : Inhabited Pair := ⟨⟨0⟩⟩                              -- 30
                                                                -- 31
instance (priority := 100) named : Inhabited Pair := ⟨⟨1⟩⟩      -- 32
                                                                -- 33
abbrev Dotted.«odd name» : Nat := 1                             -- 34
variable (x : Nat)                                              -- 35
example : True := trivial                                       -- 36
end Outer                                                       -- 37
theorem after : True := trivial                                 -- 38
'''


def pdf():
    """two pages; the second has one link directly and one inside a compressed object stream"""
    inner = b"<< /Type /Annot /Subtype /Link /Rect [ 10 20 30 40 ] /A << /S /URI /URI (https://example.org/b\\(1\\)) >> >>"
    head = b"7 0 "
    packed = zlib.compress(head + inner)
    objs = {1: b"<< /Type /Catalog /Pages 2 0 R >>",
            2: b"<< /Type /Pages /Kids [ 3 0 R 4 0 R ] /Count 2 >>",
            3: b"<< /Type /Page /Parent 2 0 R >>",
            4: b"<< /Type /Page /Parent 2 0 R /Annots [ 5 0 R 7 0 R ] >>",
            5: b"<< /Type /Annot /Subtype /Link /Rect [ 1 2 3 4 ] /A << /S /URI /URI (https://example.org/a) >> >>"}
    out = b"%PDF-1.7\n" + b"".join(b"%d 0 obj\n%s\nendobj\n" % (n, d) for n, d in objs.items())
    out += (b"6 0 obj\n<< /Type /ObjStm /N 1 /First %d /Filter /FlateDecode /Length %d >>\nstream\n%s\nendstream\n"
            b"endobj\n%%%%EOF\n" % (len(head), len(packed), packed))
    return out


def main():
    try:
        import askianakis_crosswalk as X
    except ImportError as e:
        check(False, "tools/askianakis_crosswalk.py imports (%s)" % e)
        print("%d failure(s)" % len(failures))
        return 1
    path = "Development/Some/File.lean"

    def at(line):
        return X.declaration_at(LEAN, line, path)

    def named(line, parts, what):
        got = at(line)
        check(got.get("parts") == parts, "%s (line %d): %s" % (what, line, got.get("parts") or got.get("reason")))

    first = ["Outer", "Inner", "Deep", "first"]
    named(11, first, "nested namespaces, a section between them")
    named(13, first, "a line inside a proof")
    named(12, first, "a string that mentions a namespace changes nothing")
    named(9, first, "the doc comment belongs to the declaration after it")
    named(10, first, "so does the attribute")
    private = ["_private", "Development", "Some", "File", 0, "Outer", "Inner", "Deep", "hidden'"]
    named(15, private, "a private declaration, with the module from the path")
    check(at(15).get("private") is True and at(11).get("private") is False, "private is said")
    named(18, ["Elsewhere", "moved"], "_root_ leaves the namespaces")
    named(20, ["Outer", "Inner", "Deep", "chosen"], "`open ... in` belongs to the declaration; universes dropped")
    named(22, ["Outer", "Inner", "Deep", "chosen"], "its body")
    named(28, ["Outer", "Pair"], "a field line falls in its structure, after `end` of section and namespaces")
    named(32, ["Outer", "named"], "a named instance with a priority")
    named(34, ["Outer", "Dotted", "odd name"], "a dotted name with a quoted part")
    named(38, ["after"], "after the last `end`")
    for line, word in ((30, "instance"), (36, "example"), (5, "namespace"), (24, "end"), (35, "variable"),
                       (3, "no declaration"), (14, "no declaration"), (99, "line")):
        got = at(line)
        check("parts" not in got and word in got.get("reason", ""),
              "line %d is not resolved and says why: %s" % (line, got))

    pages = X.pdf_links(pdf())
    check(len(pages) == 2 and pages[0] == [], "two pages, the first without links: %s" % pages[:1])
    check([(a["uri"], a["rect"]) for a in pages[1]]
          == [("https://example.org/a", [1.0, 2.0, 3.0, 4.0]), ("https://example.org/b(1)", [10.0, 20.0, 30.0, 40.0])],
          "a direct link and one in an object stream: %s" % pages[1:])

    print("%d failure(s)" % len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
