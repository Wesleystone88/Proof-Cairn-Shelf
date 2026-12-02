#!/usr/bin/env python3
"""Two fingerprints for a reading list (FRAMEWORK.md Addendum 6, stone 2a).

    python -I tools/reading_list_fingerprint.py INDEX TOP [--json OUT.json]
    python -I tools/reading_list_fingerprint.py INDEX --all-portable OUT.json
    python -I tools/reading_list_fingerprint.py INDEX --portable-of NAMES.json --out OUT.json
    python -I tools/reading_list_fingerprint.py --compare A.json B.json

--portable-of hashes only the declaration lines named in NAMES.json (a JSON list,
or the keys of an --all-portable file), for indexes too big for --all-portable.

A bulk file made WITHOUT --binder-blind is a bare map {name: hash}, exactly as
before. One made WITH it is {"binder_blind": true, "hashes": {name: hash}}, so the
scheme is in the file even where two hashes happen to be equal. --compare sets two
bulk files side by side and refuses (exit 2) to compare one scheme with the other.

--binder-blind (A DRAFT, not adopted) goes with any of the three: the portable
hashes are made exactly as below except that every binder name is replaced by one
fixed placeholder and every binder kind by "default". lean4export merges
expressions that differ only in those and keeps whichever it met first, so the
ordinary portable hash can differ between exports with different contents. The
ordinary fingerprint stays the default and is unchanged; the two kinds must not
be compared with each other. The shelf-local fingerprint is the same either way.

Written 2026-11-30 by Claude in chat; changed the same day by Claude Code after a
review by Codex (the list hashes no longer include the top; an opaque's value is
in the shelf-local hash; inductive tops work; look-alike names are kept).
Tested by tests/check_reading_list_fingerprint.py.

WHAT IS FINGERPRINTED. Exactly the reading list of TOP, as tools/reading_list.py
makes it: the declarations met that are not theorems. Which ones are met is
decided by that tool's walk. TOP is NOT in the list.

TOP gets a hash of its own, "top_portable": for a theorem or an opaque, its
statement only (name, level parameters, type); otherwise the whole declaration,
because a definition's value is part of what it says. A name inside an inductive
block means the whole block.

SHELF-LOCAL fingerprint: SHA-256 over the exact export lines of the listed
declarations and of every line they point to (expressions, names and their
prefixes, levels), in export order, each line followed by "\\n". It changes if
the export is renumbered, even when nothing it means changes.

PORTABLE fingerprint: each declaration is written in a name-resolved form, in
which file ids are replaced by what they stand for:
  * a name becomes the list of its parts, strings and numbers kept apart;
  * a level becomes its structure, for example ["max", ["param", ["u"]], "zero"];
  * an expression becomes the SHA-256 of its own node with its children's
    hashes in place of their ids (a Merkle hash), so equal subterms hash
    equally wherever they sit in the file.
A declaration's portable hash is the SHA-256 of its declaration line with every
name, level and expression id replaced that way (canonical JSON). TOP counts
with its name, level parameters and type only. The list's portable fingerprint
is the SHA-256 of the sorted declaration hashes, one per line. It does not
change when the export is renumbered, and it changes when anything on a listed
declaration's line changes, binder names included. It records the syntax, not
the meaning.

Standard library only; reads the index through tools/index_read.py and uses
tools/reading_list.py's walk.
"""
import argparse
import bisect
import hashlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR    # noqa: E402
import reading_list as RL  # noqa: E402

THEOREM, OPAQUE, INDUCTIVE = (IR.DECL_KINDS.index(k) for k in ("thm", "opaque", "inductive"))
BINDERS = IR.BINDERS
NAME_KEYS = {"name", "induct", "ctor"}                 # a single name id
NAME_LIST_KEYS = {"all", "levelParams"}                # a list of name ids
EXPR_KEYS = {"type", "value", "rhs"}                   # an expression id
BLIND_NAME = ["_"]                                     # every binder's name under --binder-blind


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def sha(b):
    return hashlib.sha256(b).hexdigest()


class Portable:
    """Name-resolved forms, memoized."""

    def __init__(self, ix, binder_blind=False):
        self.ix, self.binder_blind = ix, binder_blind
        self._names, self._levels, self._exprs = {0: []}, {0: "zero"}, {}

    def name(self, i):
        out = self._names.get(i)
        if out is None:
            kind, pre, num = self.ix.name(i)
            part = self.ix.name_part(i).decode("utf-8") if kind == 1 else num
            out = self.name(pre) + [part]
            self._names[i] = out
        return out

    def level(self, i):
        out = self._levels.get(i)
        if out is None:
            kind, a, b = self.ix.level(i)
            if kind == 1:
                out = ["succ", self.level(a)]
            elif kind == 2:
                out = ["max", self.level(a), self.level(b)]
            elif kind == 3:
                out = ["imax", self.level(a), self.level(b)]
            elif kind == 4:
                out = ["param", self.name(a)]
            else:
                raise IR.BadIndex("level %d has unknown kind %d" % (i, kind))
            self._levels[i] = out
        return out

    def children(self, i):
        kind, flags, a, b, c = self.ix.expr(i)
        if kind in (3,):
            return [a, b]
        if kind in (4, 5):
            return [a, b]
        if kind == 6:
            body, _ = IR.LET.unpack_from(self.ix.f["let.rows"], 8 * c)
            return [a, b, body]
        if kind == 7:
            return [c]
        if kind == 8:
            return [a]
        return []

    def expr(self, root):
        """Merkle hash of expression `root` (iterative, children first)."""
        memo = self._exprs
        stack = [root]
        while stack:
            i = stack[-1]
            if i in memo:
                stack.pop()
                continue
            pending = [k for k in self.children(i) if k not in memo]
            if pending:
                stack.extend(pending)
                continue
            stack.pop()
            memo[i] = sha(canon(self._node(i)))
        return memo[root]

    def _node(self, i):
        kind, flags, a, b, c = self.ix.expr(i)
        h = self._exprs
        if kind == 0:
            return ["bvar", a]
        if kind == 1:
            return ["sort", self.level(a)]
        if kind == 2:
            us = [IR.U32.unpack_from(self.ix.f["us.u32"], 4 * k)[0] for k in range(b, b + c)]
            return ["const", self.name(a), [self.level(u) for u in us]]
        if kind == 3:
            return ["app", h[a], h[b]]
        if kind in (4, 5):
            head = "lam" if kind == 4 else "forallE"
            if self.binder_blind:
                return [head, "default", BLIND_NAME, h[a], h[b]]
            return [head, BINDERS[flags], self.name(c), h[a], h[b]]
        if kind == 6:
            body, nm = IR.LET.unpack_from(self.ix.f["let.rows"], 8 * c)
            bound = BLIND_NAME if self.binder_blind else self.name(nm)
            return ["letE", bound, bool(flags & 1), h[a], h[b], h[body]]
        if kind == 7:
            return ["proj", self.name(a), b, h[c]]
        if kind == 8:
            return ["mdata", json.loads(self.ix.blob(b).decode("utf-8")), h[a]]
        if kind == 9:
            return ["natVal", self.ix.blob(a).decode("utf-8")]
        if kind == 10:
            return ["strVal", self.ix.blob(a).decode("utf-8")]
        raise IR.BadIndex("expression %d has unknown kind %d" % (i, kind))

    def resolve(self, obj, key=None):
        """A declaration line's JSON with every id replaced by its portable form."""
        if isinstance(obj, dict):
            return {k: self.resolve(v, k) for k, v in obj.items()}
        if isinstance(obj, list):
            if key in NAME_LIST_KEYS or (key == "ctors" and all(isinstance(x, int) for x in obj)):
                return [self.name(x) for x in obj]
            return [self.resolve(x) for x in obj]
        if isinstance(obj, int) and not isinstance(obj, bool):
            if key in NAME_KEYS:
                return self.name(obj)
            if key in EXPR_KEYS:
                return self.expr(obj)
        return obj

    def declaration(self, d, statement_only=False):
        line = json.loads(self.ix.decl_line(d).decode("utf-8"))
        if statement_only:
            (kind, body), = line.items()
            line = {kind: {k: body[k] for k in ("name", "levelParams", "type")}, "statement_only": True}
        return sha(canon(self.resolve(line)))


class Lines:
    """Export line numbers and exact bytes for names, levels, expressions and declarations."""

    def __init__(self, ix):
        self.ix = ix
        self.nonexpr = ix._non_expression_lines()[0]
        exc = ix.f["exc.line"]
        self.exc = {IR.U32.unpack_from(exc, 4 * k)[0]: k for k in range(ix.counts["exc"])}

    def name_line(self, i):
        return IR.U32.unpack_from(self.ix.f["name.line"], 4 * i)[0]

    def level_line(self, i):
        return IR.U32.unpack_from(self.ix.f["level.line"], 4 * i)[0]

    def expr_line(self, i):
        lines, L = self.nonexpr, i
        while True:
            k = bisect.bisect_right(lines, L)
            if L - k == i and (k == 0 or lines[k - 1] != L):
                return L
            L = i + k

    def exact(self, no, made):
        k = self.exc.get(no)
        return self.ix._str("exc", k) if k is not None else made


def closure(ix, P, decls):
    """(line number -> exact bytes) for the declarations and everything they point to."""
    L = Lines(ix)
    out, names, levels, seen = {}, set(), set(), set()

    def add_name(n):
        while n and n not in names:
            names.add(n)
            n = ix.name(n)[1]

    def add_level(lv):
        stack = [lv]
        while stack:
            x = stack.pop()
            if x == 0 or x in levels:
                continue
            levels.add(x)
            kind, a, b = ix.level(x)
            if kind == 1:
                stack.append(a)
            elif kind in (2, 3):
                stack += (a, b)
            elif kind == 4:
                add_name(a)

    def walk(root):
        stack = [root]
        while stack:
            i = stack.pop()
            if i in seen:
                continue
            seen.add(i)
            kind, flags, a, b, c = ix.expr(i)
            if kind == 1:
                add_level(a)
            elif kind == 2:
                add_name(a)
                for k in range(b, b + c):
                    add_level(IR.U32.unpack_from(ix.f["us.u32"], 4 * k)[0])
            elif kind in (4, 5):
                add_name(c)
            elif kind == 6:
                add_name(IR.LET.unpack_from(ix.f["let.rows"], 8 * c)[1])
            elif kind == 7:
                add_name(a)
            stack.extend(P.children(i))

    def ids_in(obj, roots, key=None):
        """Add the names on a declaration line; collect its expression ids."""
        if isinstance(obj, dict):
            for k, v in obj.items():
                ids_in(v, roots, k)
        elif isinstance(obj, list):
            for x in obj:
                ids_in(x, roots, key)
        elif isinstance(obj, int) and not isinstance(obj, bool):
            if key in NAME_KEYS or key in NAME_LIST_KEYS or key == "ctors":
                add_name(obj)
            elif key in EXPR_KEYS:
                roots.append(obj)

    for d in decls:
        out[ix.decl(d)[4]] = ix.decl_line(d)
        roots = []
        ids_in(json.loads(ix.decl_line(d).decode("utf-8")), roots)
        for r in roots:                      # every line it points to, an opaque's value too
            walk(r)
    for n in names:
        no = L.name_line(n)
        out[no] = L.exact(no, ix.name_line_bytes(n))
    for lv in levels:
        no = L.level_line(lv)
        out[no] = L.exact(no, ix.level_line_bytes(lv))
    for e in seen:
        no = L.expr_line(e)
        out[no] = L.exact(no, ix.expr_line(e))
    return out


def fingerprints(ix, top_full, binder_blind=False):
    p = RL.ReadingList(ix, top_full)
    entries = sorted(d for d in p.depth if d != p.top and ix.decl(d)[0] != THEOREM)
    P = Portable(ix, binder_blind)
    hashes = sorted(P.declaration(d) for d in entries)
    statement = ix.decl(p.top)[0] in (THEOREM, OPAQUE)
    lines = closure(ix, P, entries)
    local = hashlib.sha256()
    for no in sorted(lines):
        local.update(lines[no] + b"\n")
    out = {
        "top": top_full,
        "index_fingerprint": ix.fingerprint,
        "declarations": len(entries),
        "lines": len(lines),
        "shelf_local": local.hexdigest(),
        "portable": sha("\n".join(hashes).encode("ascii")),
        "top_portable": P.declaration(p.top, statement),
        "top_portable_covers": "statement only" if statement else "the whole declaration",
    }
    if binder_blind:
        out["binder_blind"] = True
    return out


def all_portable(ix, binder_blind=False):
    """{name of each declaration line: its portable hash}, for whole-export comparisons.
    Names that print alike (one part "A.B" and two parts "A", "B") get their parts
    appended, so that no declaration is dropped."""
    P = Portable(ix, binder_blind)
    display = [ix.name_full(ix.decl(d)[1]) for d in range(ix.counts["decl"])]
    seen = {}
    for name in display:
        seen[name] = seen.get(name, 0) + 1
    out = {}
    for d, name in enumerate(display):
        key = name if seen[name] == 1 else "%s %s" % (name, canon(P.name(ix.decl(d)[1])).decode("utf-8"))
        if key in out:
            raise IR.BadIndex("two declaration lines have the name %s" % key)
        out[key] = P.declaration(d)
    return out


def portable_of(ix, names, binder_blind=False):
    """{name: portable hash} for the named declaration lines only. A line goes by the
    name of its first constant. A name that is absent, or that two lines print
    alike, is an error, so nothing is silently skipped or guessed."""
    wanted = set(names)
    rows = {}
    for d in range(ix.counts["decl"]):
        full = ix.name_full(ix.decl(d)[1])
        if full in wanted:
            rows.setdefault(full, []).append(d)
    absent = sorted(wanted - set(rows))
    twice = sorted(n for n, r in rows.items() if len(r) > 1)
    if absent or twice:
        raise IR.BadIndex("not found: %s; printed by two lines: %s" % (absent[:10] or "none", twice[:10] or "none"))
    P = Portable(ix, binder_blind)
    return {n: P.declaration(r[0]) for n, r in sorted(rows.items())}


def bulk_file(hashes, binder_blind):
    """What a bulk mode writes: the bare map for strict, a marked wrapper for binder-blind."""
    return {"binder_blind": True, "hashes": hashes} if binder_blind else hashes


def read_bulk(path):
    """(binder_blind, {name: hash}) from a file written by a bulk mode."""
    with open(path, encoding="utf-8") as f:
        obj = json.load(f)
    if not isinstance(obj, dict):
        raise IR.BadIndex("%s is not a bulk fingerprint file" % path)
    if set(obj) == {"binder_blind", "hashes"} and obj["binder_blind"] is True and isinstance(obj["hashes"], dict):
        return True, obj["hashes"]
    return False, obj


def compare_bulk(path_a, path_b):
    """{same, differ, only_a, only_b} for two bulk files of the same scheme; BadIndex otherwise."""
    blind_a, a = read_bulk(path_a)
    blind_b, b = read_bulk(path_b)
    if blind_a != blind_b:
        raise IR.BadIndex("mixed schemes: %s is %s and %s is %s; their hashes are not comparable"
                          % (path_a, "binder-blind" if blind_a else "strict",
                             path_b, "binder-blind" if blind_b else "strict"))
    both = sorted(set(a) & set(b))
    return {"binder_blind": blind_a, "same": sum(1 for n in both if a[n] == b[n]),
            "differ": [n for n in both if a[n] != b[n]],
            "only_a": sorted(set(a) - set(b)), "only_b": sorted(set(b) - set(a))}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("index", nargs="?")
    ap.add_argument("top", nargs="?")
    ap.add_argument("--json")
    ap.add_argument("--all-portable")
    ap.add_argument("--portable-of", metavar="NAMES.json")
    ap.add_argument("--out", help="where --portable-of writes")
    ap.add_argument("--binder-blind", action="store_true", help="ignore binder names and kinds (a draft)")
    ap.add_argument("--compare", nargs=2, metavar=("A.json", "B.json"), help="compare two bulk files")
    a = ap.parse_args(argv)
    if a.compare:
        try:
            r = compare_bulk(*a.compare)
        except IR.BadIndex as e:
            print("refused: %s" % e)
            return 2
        print("%s: same %d, differ %d, only in the first %d, only in the second %d"
              % ("binder-blind" if r["binder_blind"] else "strict", r["same"], len(r["differ"]),
                 len(r["only_a"]), len(r["only_b"])))
        for n in r["differ"][:20]:
            print("  differs: %s" % n)
        return 0
    if not a.index:
        ap.error("an INDEX is needed (or --compare A.json B.json)")
    ix = IR.Index(a.index)
    if a.portable_of:
        if not a.out:
            ap.error("--portable-of needs --out")
        with open(a.portable_of, encoding="utf-8") as f:
            given = json.load(f)
        names = list(read_bulk(a.portable_of)[1] if isinstance(given, dict) else given)
        with open(a.out, "w", encoding="utf-8", newline="\n") as f:
            json.dump(bulk_file(portable_of(ix, names, a.binder_blind), a.binder_blind), f,
                      ensure_ascii=False, sort_keys=True, indent=0)
    if a.all_portable:
        with open(a.all_portable, "w", encoding="utf-8", newline="\n") as f:
            json.dump(bulk_file(all_portable(ix, a.binder_blind), a.binder_blind), f,
                      ensure_ascii=False, sort_keys=True, indent=0)
    if a.top:
        out = fingerprints(ix, a.top, a.binder_blind)
        print(json.dumps(out, indent=1, sort_keys=True))
        if a.json:
            with open(a.json, "w", encoding="utf-8", newline="\n") as f:
                json.dump(out, f, ensure_ascii=False, sort_keys=True, indent=1)
    ix.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
