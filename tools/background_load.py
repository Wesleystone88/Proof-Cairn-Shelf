#!/usr/bin/env python3
"""For each row of a readable edition's "Known results" table: how much of the proof leans on its file?

    python -I tools/background_load.py INDEX MODULES.tsv TREE.md INDEX.md TOP OUT.json

Written 2 December 2026 by Claude Code for launch L3. Descriptive only: weight inside this proof is
not mathematical importance, and "known in the literature" is the edition's own classification.

For each row of the "Known results" table of INDEX.md, its file (the `file` column; `further files` are
not used) is turned into a module name (`New/Reduction/Zeros/PrimeNumberTheorem` -> the module of that
name). Reported, per file:
  defined      constants the module list (tools/lean/ModuleOf.lean on the same environment) gives to it
  reached      of its declarations, those TOP reaches (by this program's own walk from TOP)
  outside_use  distinct declarations OUTSIDE the file that use one of its declarations directly (the
               uses are the spine's own: tools/spine_c's walk, `A uses B` when B's name is in A's type
               or value). Only declarations TOP reaches are counted, as users and as reached. An export
               can have several roots (Sernau's has five), so it can hold declarations that TOP does
               not reach; they stay out of every count here except `defined`.
  largest      the largest spine region among its declarations
The three inputs are joined by printed name, and a join that cannot be trusted stops the run: a name
the module list gives two modules; two reached declarations that print alike; a reached declaration
missing from the module list or from the spine tree.
Standard library only.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR        # noqa: E402
import spine_fast as SF        # noqa: E402

LINE = re.compile(r"^((?:  )*)- `(.*)` \((\d+)\)$")


def known_rows(path):
    rows, inside = [], False
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("## "):
                inside = line == "## Known results"
                continue
            if inside and line.startswith("| ") and not line.startswith("| result "):
                cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
                rows.append(cells)
    return rows


def main(argv):
    index, tsv, tree, idx_md, top, out = argv
    module_of, per_module = {}, {}
    with open(tsv, "rb") as f:
        for line in f.read().split(b"\n"):
            if line:
                n, m = line.decode("utf-8").split("\t")
                if module_of.get(n, m) != m:
                    sys.exit("the module list names %s twice, in %s and %s" % (n, module_of[n], m))
                module_of[n] = m
                per_module[m] = per_module.get(m, 0) + 1
    region = {}
    with open(tree, encoding="utf-8") as f:
        for line in f:
            m = LINE.match(line.rstrip("\n"))
            if m:
                region[m.group(2)] = int(m.group(3))
    ix = IR.Index(index, check=False)
    name_of = {}
    for d in range(ix.counts["decl"]):
        name_of[d] = ix.name_full(ix.decl(d)[1])
    top_decl = [d for d, n in name_of.items() if n == top][0]
    uses = SF.walk(ix, top_decl)
    reached = set(uses.at) | {top_decl}
    spelled = {}
    for d in sorted(reached):
        n = name_of[d]
        if n in spelled:
            sys.exit("two reached declarations print alike: %s (rows %d and %d)" % (n, spelled[n], d))
        spelled[n] = d
    for what, have in (("module list", module_of), ("spine tree", region)):
        missing = sorted(n for n in spelled if n not in have)
        if missing:
            sys.exit("%d reached declarations are missing from the %s, e.g. %s"
                     % (len(missing), what, ", ".join(missing[:5])))
    mod_of_decl = {d: module_of.get(n) for d, n in name_of.items()}
    # users outside each module, per module: set of declaration rows
    outside = {}
    for d in uses.at:
        md = mod_of_decl.get(d)
        for t in uses[d]:
            mt = mod_of_decl.get(t)
            if mt is not None and mt != md:
                outside.setdefault(mt, set()).add(d)
    by_module = {}
    for d, m in mod_of_decl.items():
        if d in uses.at or d == top_decl:
            by_module.setdefault(m, []).append(d)
    rows = []
    for cells in known_rows(idx_md):
        result, file_ = cells[0], cells[1].strip("`")
        module = file_.replace("/", ".")
        decls = by_module.get(module, [])
        reg = [(region[name_of[d]], name_of[d]) for d in decls]
        big = max(reg) if reg else (0, "")
        rows.append({"result": result, "file": file_, "module": module,
                     "in_module_list": module in per_module, "defined": per_module.get(module, 0),
                     "reached": len(decls), "outside_use": len(outside.get(module, ())),
                     "largest_region": big[0], "largest_name": big[1]})
    with open(out, "x", encoding="utf-8", newline="\n") as f:
        json.dump({"index_fingerprint": ix.fingerprint, "rows": rows}, f, ensure_ascii=False, indent=1)
    print("rows:", len(rows), "files in the module list:", sum(1 for r in rows if r["in_module_list"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
