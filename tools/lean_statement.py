#!/usr/bin/env python3
"""The statement of a declaration as the source file writes it: its docstring, and its header from the keyword
to the `:=` (or `where`, or the first pattern), with line numbers.

Written 5 December 2026 by Claude Code (JOBs 151 and 155 of prompts/CC-15-L5.md). It uses the name reader of
tools/askianakis_crosswalk.py and has its limits: commands start at the left margin; it is not a Lean parser.
Standard library only.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import askianakis_crosswalk as X  # noqa: E402

KEYWORD = re.compile(r"(?<![\w.'])(theorem|lemma|def|abbrev|instance|structure|class|inductive|opaque|axiom)(?![\w'])")


def header_end(clean, at):
    """the offset just past the header that starts at `at`: past its own `:=` or `where`, or before the first
    pattern line; None if the text ends first"""
    depth, lets, i, n = 0, 0, at, len(clean)
    # a pattern line is `| pattern`, with space after the bar; `|x - y|` opening a line is an absolute value
    token = re.compile(r":=|[(\[{⦃⟨]|[)\]}⦄⟩]|(?<![\w.'])(?:let|letI|have|haveI|where)(?![\w'])|\n[ \t]*\|(?=\s)")
    while i < n:
        m = token.search(clean, i)
        if not m:
            return None
        t, i = m.group(0), m.end()
        if t in "([{⦃⟨":
            depth += 1
        elif t in ")]}⦄⟩":
            depth -= 1
        elif depth:
            continue
        elif t == ":=":
            if not lets:
                return i
            lets -= 1
        elif t == "where":
            return i
        elif t.startswith("\n"):
            return m.start()
        else:
            lets += 1
    return None


def find(text, path, printed):
    """{statement, statement_lines, docstring, docstring_lines} of the declaration that prints as `printed` in
    this file (path relative to its source root), or None"""
    clean, docs = X.blank_comments(text)
    lines = text.split("\n")
    starts = [0] + [m.end() for m in re.finditer("\n", clean)]
    for c in X.commands(clean):
        if c["kind"] != "declaration":
            continue
        got = X.declaration_at(text, c["line"], path)
        if "parts" not in got or X.spell(got["parts"]) != printed:
            continue
        word = KEYWORD.search(clean, starts[got["first_line"] - 1])
        if word is None:
            return None
        line_of = lambda offset: clean.count("\n", 0, offset) + 1
        first = line_of(word.start())
        end = header_end(clean, word.start())
        if end is None:
            return None
        last = line_of(end - 1)
        statement = text[starts[first - 1]:end].rstrip()
        doc = [(a, b) for a, b in docs if got["first_line"] <= a and b <= first]
        return {"statement": statement, "statement_lines": [first, last],
                "docstring": "\n".join(lines[doc[-1][0] - 1:doc[-1][1]]).strip() if doc else None,
                "docstring_lines": list(doc[-1]) if doc else None}
    return None
