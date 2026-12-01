#!/usr/bin/env python3
"""Mark what a kernel needs to check some tops: lean4export's closure rules.

    python -I tools/kernel_closure.py INDEX TOP [TOP ...] --marks FOLDER [--json OUT.json]
    then: python -I tools/kernel_closure.py INDEX --verify FOLDER
    then: python -I tools/cut_export.py INDEX FOLDER OUT.ndjson --stats OUT.json

Written 2026-11-30 by Claude in chat; changed the same day by Claude Code after a
review by Codex (it now refuses an incomplete Quot package, a literal whose
helper is missing and a constant with no declaration; marks carry a record that
--verify checks). Tested by tests/check_kernel_closure.py.

REFUSALS. The walk stops with a message, and writes no marks, if something it
needs is not declared in the export: a constant or projected structure; Nat for a
number literal; Char.ofNat or String.ofList for a string literal; any of the four
Quot names or Eq once one of them is reached.

tools/cut_export.py reads only the two marks files and cannot tell which index
they came from. --verify compares them with the record (marks.json) written
beside them: run it between the two.

WHY A SECOND RULEBOOK. tools/path_find.py answers "what does this proof really
use", and skips number and string literals on purpose. A file handed to a kernel
checker needs more than that, or the checker stops at a missing part. These are
the rules lean4export follows when it is given roots after `--`, and that
Comparator relies on:

  1. ROOTS: the tops, plus every kernel built-in this export defines, from the
     list Comparator's export-targets.txt uses for the RH challenge: Nat and its
     accelerated operations, String, String.mk, String.ofList, Char, Char.ofNat,
     List, eagerReduce, optParam, autoParam, semiOutParam and outParam.
  2. WALK each declaration's type and value (an opaque's value too: the kernel
     checks it); an axiom or quot by its type; an inductive block whole, by the
     types of all its constants and all its recursor rules.
  3. QUOT: if any of Quot, Quot.mk, Quot.lift or Quot.ind is reached, all four
     are kept, and so is Eq.
  4. LITERALS: a number literal reaches Nat; a string literal reaches
     Char.ofNat and String.ofList.

Every expression under a kept declaration is marked too, so tools/cut_export.py
can write the cut with nothing pointing at a dropped line.

Writes decl.marks and expr.marks (one byte per id, 1 = kept), the same format
tools/reductor_sweep.py writes. Standard library only.
"""
import argparse
import hashlib
import json
import os
import struct
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR  # noqa: E402

BUILTINS = ("Nat Nat.add Nat.sub Nat.mul Nat.pow Nat.gcd Nat.div Nat.mod Nat.beq Nat.ble "
            "Nat.land Nat.lor Nat.xor Nat.shiftLeft Nat.shiftRight String String.mk String.ofList "
            "Char Char.ofNat List eagerReduce optParam autoParam semiOutParam outParam").split()
QUOT = ("Quot", "Quot.mk", "Quot.lift", "Quot.ind")
INDUCTIVE = 5
K_CONST, K_APP, K_LAM, K_FORALL, K_LET, K_PROJ, K_MDATA, K_NAT, K_STR = 2, 3, 4, 5, 6, 7, 8, 9, 10


def closure(ix, tops):
    names = ix.find_names(list(tops) + BUILTINS + list(QUOT) + ["Eq"])
    decl_of = {}
    for d in range(ix.counts["decl"]):
        for row in ix.decl_consts(d):
            decl_of[row[0]] = d
    missing = [t for t in tops if t not in names or names[t] not in decl_of]
    if missing:
        raise SystemExit("not defined in this export: %s" % ", ".join(missing))
    present = [b for b in BUILTINS if b in names and names[b] in decl_of]
    quot_decls = {decl_of[names[q]] for q in QUOT if q in names and names[q] in decl_of}

    def required(wanted, why):
        absent = [n for n in wanted if names.get(n) not in decl_of]
        if absent:
            raise SystemExit("%s needs %s, not declared in this export" % (why, ", ".join(absent)))
        return [decl_of[names[n]] for n in wanted]

    str_helpers = ("Char.ofNat", "String.ofList")

    dm = bytearray(ix.counts["decl"])
    em = bytearray(ix.counts["expr"])
    expr, lets = ix.f["expr.rows"], ix.f["let.rows"]
    queue = deque()
    flags = {"quot": False}

    def keep(d):
        if d is not None and not dm[d]:
            dm[d] = 1
            queue.append(d)
            if d in quot_decls and not flags["quot"]:
                flags["quot"] = True
                for q in required(QUOT + ("Eq",), "the Quot package"):
                    keep(q)

    for t in list(tops) + present:
        keep(decl_of[names[t]])
    while queue:
        d = queue.popleft()
        kind, _, ty, value = ix.decl(d)[:4]
        if kind == INDUCTIVE:
            stack = [c[3] for c in ix.decl_consts(d)] + [r[3] for r in ix.decl_rules(d)]
        else:
            stack = [ty] if value == IR.NONE else [ty, value]
        while stack:
            e = stack.pop()
            if em[e]:
                continue
            em[e] = 1
            code, a, b, c = struct.unpack_from("<BIII", expr, 13 * e)
            k = code & 15
            if (k == K_CONST or k == K_PROJ) and a not in decl_of:
                raise SystemExit("%s, under %s, uses %s, which has no declaration in this export"
                                 % ("expression %d" % e, ix.name_full(ix.decl(d)[1]), ix.name_full(a)))
            if k == K_CONST:
                keep(decl_of[a])
            elif k in (K_APP, K_LAM, K_FORALL):
                stack += (a, b)
            elif k == K_LET:
                stack += (a, b, struct.unpack_from("<II", lets, 8 * c)[0])
            elif k == K_PROJ:
                keep(decl_of[a])
                stack.append(c)
            elif k == K_MDATA:
                stack.append(a)
            elif k == K_NAT:
                keep(required(("Nat",), "a number literal under %s" % ix.name_full(ix.decl(d)[1]))[0])
            elif k == K_STR:
                for s in required(str_helpers, "a string literal under %s" % ix.name_full(ix.decl(d)[1])):
                    keep(s)
    return dm, em, {"tops": list(tops), "builtins_present": present,
                    "quot_package": flags["quot"],
                    "declarations_kept": sum(dm), "declarations_total": ix.counts["decl"],
                    "expressions_kept": sum(em), "expressions_total": ix.counts["expr"],
                    "index_fingerprint": ix.fingerprint}


MARK_FILES = ("decl.marks", "expr.marks")


def sha_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(8 << 20), b""):
            h.update(block)
    return h.hexdigest()


def verify(ix, folder):
    """None if the marks in `folder` were made from this index and are unchanged,
    otherwise what is wrong."""
    try:
        with open(os.path.join(folder, "marks.json"), encoding="utf-8") as f:
            record = json.load(f)
    except OSError:
        return "there is no marks.json"
    if record["index_fingerprint"] != ix.fingerprint:
        return "the marks were made from another index (%s...)" % record["index_fingerprint"][:16]
    for name in MARK_FILES:
        if sha_file(os.path.join(folder, name)) != record["marks_sha256"][name]:
            return "%s changed since it was written" % name
    return None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("index")
    ap.add_argument("tops", nargs="*")
    ap.add_argument("--marks")
    ap.add_argument("--json")
    ap.add_argument("--verify", metavar="FOLDER", help="check marks against this index, and stop")
    a = ap.parse_args(argv)
    ix = IR.Index(a.index)
    if a.verify:
        wrong = verify(ix, a.verify)
        ix.close()
        print("marks OK" if wrong is None else "MARKS NOT USABLE: %s" % wrong)
        return 0 if wrong is None else 1
    if not a.tops or not a.marks:
        ap.error("give one or more tops and --marks FOLDER, or --verify FOLDER")
    dm, em, info = closure(ix, a.tops)
    os.makedirs(a.marks, exist_ok=True)
    for name, data in zip(MARK_FILES, (dm, em)):
        with open(os.path.join(a.marks, name), "wb") as f:
            f.write(bytes(data))
    record = {"index_fingerprint": ix.fingerprint, "tops": a.tops,
              "marks_sha256": {name: sha_file(os.path.join(a.marks, name)) for name in MARK_FILES}}
    with open(os.path.join(a.marks, "marks.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(record, f, indent=1, sort_keys=True)
    print(json.dumps(info, indent=1, sort_keys=True))
    if a.json:
        with open(a.json, "w", encoding="utf-8", newline="\n") as f:
            json.dump(info, f, indent=1, sort_keys=True)
    ix.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
