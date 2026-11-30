#!/usr/bin/env python3
"""The definitions a person must read to trust what a declaration SAYS.

    python -I tools/reading_list.py INDEX TOP [--json] [--md OUT.md]

A proof checker vouches for proofs. It cannot vouch that a statement means what
you think it means; for that, somebody reads the definitions the statement is
built from. This lists them, from a pcs-index/1 index.

THE RULES. Starting at TOP, breadth-first:

  declaration met          what is walked (what it can lead to)
  ----------------------   ------------------------------------------------
  the TOP, if a theorem    its statement (type) only, never its proof
  any other theorem        NOTHING. It is listed and not entered: not its
                           proof and not its statement
  definition               its type and its value
  inductive block          the types of its types, constructors and
                           recursors, and its recursor rules
  opaque                   its type only (its value is never unfolded)
  axiom, quot              its type
  (a TOP that is not a theorem is walked like any other of its kind)

"A uses B" is as in tools/path_find.py: B's name appears as a constant, or A
projects a field out of structure B.

THE READING LIST is every declaration met that is not a theorem. The theorems
met are listed separately: a proof of a given statement cannot change what a
definition means (proofs of one proposition are all equal to the kernel).

LIMITS.
  * A proof written directly inside a definition's value is walked like the rest
    of the value, and a proof declared as a definition is walked as one, because
    telling them apart needs a type checker. The list can be longer than needed.
  * Number and string literals do not pull in Nat or String by themselves.
  * Notation, implicit arguments and instances are only visible here as the
    constants they became.
  * Nothing here says that the definitions are right, only which ones to read.

Standard library only.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR  # noqa: E402
import path_find as PF   # noqa: E402

THEOREM, OPAQUE = IR.DECL_KINDS.index("thm"), IR.DECL_KINDS.index("opaque")


class ReadingList(PF.Paths):
    """path_find's walk, with fewer roots per declaration."""

    def _roots(self, d):
        kind, _, ty, _ = self.ix.decl(d)[:4]
        if kind == THEOREM:
            return [ty] if d == self.top else []
        if kind == OPAQUE:
            return [ty]
        return super()._roots(d)

    def split(self):
        """(definitions to read, theorems met), each [(name, kind, hops)] nearest first."""
        met = self.needed()
        return [x for x in met if x[1] != "thm"], [x for x in met if x[1] == "thm"]


def prefix(name):
    return name.split(".", 1)[0]


def markdown(top, reading, theorems, undefined, fingerprint):
    kinds, groups = {}, {}
    for name, kind, _ in reading:
        kinds[kind] = kinds.get(kind, 0) + 1
        groups.setdefault(prefix(name), []).append(name)
    order = sorted(groups, key=lambda p: (-len(groups[p]), p))
    out = ["# Reading list for `%s`" % top, "",
           "Made by `tools/reading_list.py` (its docstring has the rules). Index `%s...`." % fingerprint[:16],
           "", "**These are the definitions to read to trust what the statement SAYS. This does not "
           "check any proof, and it does not say the definitions are right.**", "",
           "| | |", "|---|---|",
           "| Declarations to read | **%s** |" % format(len(reading), ","),
           "| By kind | %s |" % ", ".join("%s %s" % (k, format(v, ",")) for k, v in sorted(kinds.items())),
           "| Name prefixes | %s |" % format(len(groups), ","),
           "| Theorems met and not entered | %s |" % format(len(theorems), ","),
           "| Longest shortest route to the top | %d hops |" % max((h for _, _, h in reading), default=0),
           "| Names used but not defined in the export | %d |" % len(undefined), "",
           "An inductive block counts once, under its first type.", "",
           "## The 50 nearest", "", "Hops from the top; ties in alphabetical order.", "",
           "| Hops | Kind | Name |", "|---|---|---|"]
    out += ["| %d | %s | `%s` |" % (h, k, n) for n, k, h in reading[:50]]
    out += ["", "## The whole list, by name prefix", "",
            "The prefix is the first part of the name. **Names only, not modules**: a prefix does not "
            "say which library or file a declaration came from.", "",
            "| Prefix | Count |", "|---|---|"]
    out += ["| `%s` | %s |" % (p, format(len(groups[p]), ",")) for p in order]
    for p in order:
        out += ["", "### `%s` (%s)" % (p, format(len(groups[p]), ",")), "",
                ", ".join("`%s`" % n for n in sorted(groups[p]))]
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("index")
    ap.add_argument("top")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--md")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        ix = IR.Index(a.index)
        p = ReadingList(ix, a.top)
    except IR.BadIndex as e:
        sys.stderr.write("BAD INDEX: %s\n" % e)
        return 2
    except PF.NotFound as e:
        sys.stderr.write("NOT FOUND: %s\n" % e)
        return 2
    reading, theorems = p.split()
    undefined = sorted(p.text(n) for n in p.undefined)
    if a.md:
        with open(a.md, "wb") as f:
            f.write(markdown(a.top, reading, theorems, undefined, ix.fingerprint).encode("utf-8"))
    row = lambda x: {"name": x[0], "kind": x[1], "hops": x[2]}  # noqa: E731
    if a.json:
        print(json.dumps({"top": a.top, "fingerprint": ix.fingerprint, "undefined": undefined,
                          "reading": [row(x) for x in reading],
                          "theorems_not_entered": [row(x) for x in theorems]},
                         ensure_ascii=False, sort_keys=True))
    else:
        print("%s: %d declarations to read, %d theorems met and not entered"
              % (a.top, len(reading), len(theorems)))
        if not a.md:
            for n, k, h in reading:
                print("%4d  %-9s %s" % (h, k, n))
    ix.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
