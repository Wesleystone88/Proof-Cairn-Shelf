#!/usr/bin/env python3
"""Do the statements mean the same in two exports?

    python -I tools/statement_check.py read INDEX OUT.json TOP [TOP ...]
    python -I tools/statement_check.py compare A.json B.json

"read" takes, for each TOP, the reading list by tools/reading_list.py's rules,
the portable hash of every declaration on it, and the portable hash of the TOP's
statement (tools/reading_list_fingerprint.py). Only those declarations are
hashed, so it works on an index too big to hash whole. It does not verify the
index's files against the manifest; it records the manifest's fingerprint.

"compare" lists, per TOP, the names only one side has and the names whose hashes
differ; a TOP that only one side has is listed as missing from the other. Exit
code 0 only if at least one TOP was compared, none is missing, nothing differs and
neither side recorded a name it could not resolve ("undefined_first", "_second").

Hashes record the syntax of a declaration, binder names included. Equal hashes
mean the two exports say the same thing in the same words; they do not say the
words are the right ones. Standard library only.
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR                    # noqa: E402
import reading_list as RL                  # noqa: E402
import reading_list_fingerprint as RF      # noqa: E402


def read(index, tops):
    ix = IR.Index(index, check=False)
    portable = RF.Portable(ix)
    out = {"index_fingerprint": ix.fingerprint, "export_sha256": ix.source["sha256"], "tops": {}}
    for top in tops:
        t0 = time.time()
        p = RL.ReadingList(ix, top)
        listed = {}
        for d in p.depth:
            kind = ix.decl(d)[0]
            if d == p.top or kind == RF.THEOREM:
                continue
            name = ix.name_full(ix.decl(d)[1])
            if name in listed:
                raise IR.BadIndex("two listed declarations print as %s" % name)
            listed[name] = {"kind": IR.DECL_KINDS[kind], "hops": p.depth[d], "portable": portable.declaration(d)}
        out["tops"][top] = {
            "reading": listed,
            "statement_portable": portable.declaration(p.top, True),
            "theorems_not_entered": len(p.split()[1]),
            "undefined": sorted(p.text(n) for n in p.undefined),
        }
        sys.stderr.write("  %s: %d declarations, %.0f s\n" % (top, len(listed), time.time() - t0))
        sys.stderr.flush()
    ix.close()
    return out


def compare(a, b):
    """{top: {"only_first", "only_second", "differ", "statement_same", sizes}}, or
    {top: {"missing": "first" or "second"}} for a TOP that only one side has."""
    out = {}
    for top in sorted(set(a["tops"]) | set(b["tops"])):
        if top not in a["tops"] or top not in b["tops"]:
            out[top] = {"missing": "first" if top not in a["tops"] else "second"}
            continue
        x, y = a["tops"][top], b["tops"][top]
        xr, yr = x["reading"], y["reading"]
        out[top] = {
            "first": len(xr), "second": len(yr),
            "only_first": sorted(set(xr) - set(yr)), "only_second": sorted(set(yr) - set(xr)),
            "differ": sorted(n for n in set(xr) & set(yr)
                             if (xr[n]["portable"], xr[n]["kind"]) != (yr[n]["portable"], yr[n]["kind"])),
            "statement_same": x["statement_portable"] == y["statement_portable"],
            "undefined_first": x["undefined"], "undefined_second": y["undefined"],
        }
    return out


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) >= 4 and argv[0] == "read":
        r = read(argv[1], argv[3:])
        with open(argv[2], "w", encoding="utf-8", newline="\n") as f:
            json.dump(r, f, ensure_ascii=False, sort_keys=True, indent=0)
        return 0
    if len(argv) == 3 and argv[0] == "compare":
        with open(argv[1], encoding="utf-8") as f:
            a = json.load(f)
        with open(argv[2], encoding="utf-8") as f:
            b = json.load(f)
        r = compare(a, b)
        print(json.dumps(r, ensure_ascii=False, sort_keys=True, indent=1))
        clean = bool(r) and all("missing" not in v and v["statement_same"]
                                and not (v["only_first"] or v["only_second"] or v["differ"])
                                and not (v["undefined_first"] or v["undefined_second"])
                                for v in r.values())
        return 0 if clean else 1
    sys.stderr.write(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
