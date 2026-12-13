#!/usr/bin/env python3
"""Build the Proof Microscope's data from the Odd Ladder's index.

    python -I samples/proof-microscope/build_data.py [--index DIR] [--export FILE] [--out DIR]

Writes data/ladder.json and data/ladder.js (the same object, assigned to
window.MICROSCOPE_DATA), in the shape of DATA-CONTRACT.md. Every node, edge,
region, route and receipt comes from the repository's own tools:

    tools/index_read.py          rows, names, lines, fingerprints
    tools/spine.py               direct uses (every edge) and dominator regions
    tools/path_find.py           reach and hop counts
    tools/path_find_readable.py  "via statement" / "via proof", routes, folding
    tools/reading_list.py        the definitions behind each statement
    tools/reading_list_fingerprint.py   which export line holds an expression
    samples/ladder/ladder-data.json     Lean's statements, moves, terms, axioms

With --roots, the data is instead data/rh-main-chain.json and .js: a chain of
declarations of a large index with captions, built by chain_data.py.

With --export, every receipt's SHA-256 is also checked against that line of the
original export file. Output depends only on the inputs: no clock, no paths.
Standard library only.
"""
import argparse
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
TOOLS = os.path.join(REPO, "tools")
sys.path.insert(0, TOOLS)
sys.path.insert(0, HERE)
import index_read as IR                 # noqa: E402
import path_find as PF                  # noqa: E402
import path_find_readable as PR         # noqa: E402
import reading_list as RL               # noqa: E402
import reading_list_fingerprint as RF   # noqa: E402
import spine as SP                      # noqa: E402

DEFAULT_INDEX = r"D:\ladder-export\ladder-index"
LADDER_DATA = os.path.join(REPO, "samples", "ladder", "ladder-data.json")
MODULE_LIST = os.path.join(HERE, "ladder-module.txt")
TOP = "Ladder.odd_meets_gauss"
INDUCTIVE = IR.DECL_KINDS.index("inductive")
KINDS = ("bvar", "sort", "const", "app", "lam", "forallE", "letE", "proj", "mdata", "natVal", "strVal")
LEAN_FILE = os.path.join(REPO, "samples", "ladder", "Ladder.lean")
RESULT = os.path.join(REPO, "samples", "ladder", "RESULT.txt")
CLEAN = "Ladder.lean checks cleanly (0 messages, 0 errors)."
TOOL_FILES = ("index_read.py", "path_find.py", "path_find_readable.py", "reading_list.py",
              "reading_list_fingerprint.py", "spine.py")


class Refused(Exception):
    pass


def sha(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(8 << 20), b""):
            h.update(block)
    return h.hexdigest()


def check_status(ladder):
    """The words for a ladder declaration's check, or None if the record does not
    support them: Lean's saved result must say it was clean, and the Lean file in
    the repository must still be the one Lean was given."""
    with open(RESULT, encoding="utf-8") as f:
        lines = [x.strip() for x in f]
    version = next((x[len("Lean: "):] for x in lines if x.startswith("Lean: ")), None)
    if CLEAN not in lines or version != ladder.get("lean_version") or sha_file(LEAN_FILE) != ladder.get("source_sha256"):
        return None
    return ("Lean %s accepted Ladder.lean (sha256 %s...) with no messages (samples/ladder/RESULT.txt). "
            "The shelf has not re-checked it." % (version.split("version ")[-1].split(",")[0],
                                                  ladder["source_sha256"][:8]))


class Source:
    """The index, with the few look-ups the builder needs. All walking of uses is
    done by the shelf's tools."""

    def __init__(self, ix):
        self.ix = ix
        self.graph = SP.IndexGraph(ix)
        self.decl_of = self.graph.decl_of
        self.portable = RF.Portable(ix)
        self.lines = RF.Lines(ix)
        # path_find_readable's "how" and folding, without starting a walk
        self.how = PR.Paths.__new__(PR.Paths)
        self.how.ix, self.how.decl_of = ix, self.decl_of

    def name(self, d):
        return self.ix.name_full(self.ix.decl(d)[1])

    def constants(self, d):
        return [row[0] for row in self.ix.decl_consts(d)]

    def roots(self, d):
        """(statement roots, body roots) of a declaration row."""
        kind, _, ty, value = self.ix.decl(d)[:4]
        if kind == INDUCTIVE:
            return ([c[3] for c in self.ix.decl_consts(d)], [r[3] for r in self.ix.decl_rules(d)])
        return ([ty], [] if value == IR.NONE else [value])

    def under(self, roots):
        """Every expression id under these roots, sorted."""
        seen, stack = set(), list(roots)
        while stack:
            e = stack.pop()
            if e not in seen:
                seen.add(e)
                stack += self.portable.children(e)
        return sorted(seen)

    def used_name(self, e):
        """The constant or projected structure expression `e` names, or None."""
        kind, _, a, _, _ = self.ix.expr(e)
        return a if KINDS[kind] in ("const", "proj") else None

    def line_receipt(self, number, made):
        k = self.lines.exc.get(number)
        raw = self.ix._str("exc", k) if k is not None else made
        return {"id": "r:%d" % number, "line": number, "sha256": sha(raw + b"\n")}

    def decl_receipt(self, d):
        return self.line_receipt(self.ix.decl(d)[4], self.ix.decl_line(d))

    def expr_receipt(self, e):
        return self.line_receipt(self.lines.expr_line(e), self.ix.expr_line(e))


def inventory(source, targets, module_rows):
    """Everything any target reaches, plus the ladder module, closed under use."""
    rows = set(module_rows)
    for t in targets:
        rows |= set(PF.Paths(source.ix, source.name(t)).depth)
    uses, todo = {}, sorted(rows)
    while todo:
        d = todo.pop()
        uses[d] = sorted(source.graph.uses(d))
        for u in uses[d]:
            if u not in rows:
                rows.add(u)
                todo.append(u)
    return sorted(rows), uses


def edge(source, user, dep):
    """(via, witness text, witness expression) for one direct use, by asking
    path_find_readable.how about each constant of `dep` that `user` names."""
    types, body = source.roots(user)
    wanted = set(source.constants(dep))
    user_const = source.constants(user)[0]
    for via, roots, where in ((PR.STATEMENT, types, "statement"), (PR.PROOF, body, "body")):
        for e in source.under(roots):
            name = source.used_name(e)
            if name in wanted and (via == PR.PROOF or source.how.how(name, user_const) == PR.STATEMENT):
                text = "expression %d refers to %s in the %s of %s" % (
                    e, source.ix.name_full(name), where, source.name(user))
                return via, text, e
    raise Refused("no witness for the use of %s by %s" % (source.name(dep), source.name(user)))


def region_rows(source, target, reached_rows, uses):
    """The spine's regions of size two or more, each checked for its single exit."""
    _, top, idom, _, order, _ = SP.spine(source.ix, source.name(target))
    if set(order) != reached_rows:
        raise Refused("spine and path_find disagree on what %s reaches" % source.name(target))
    children = {}
    for n in order:
        if n != top:
            children.setdefault(idom[n], []).append(n)
    pairs = [(u, v) for u in sorted(reached_rows) for v in uses[u]]
    out = []
    for head in sorted(order):
        members, stack = set(), [head]
        while stack:
            x = stack.pop()
            members.add(x)
            stack += children.get(x, [])
        if len(members) < 2:
            continue
        group = {"head": head, "members": members,
                 "inputs": {v for u, v in pairs if u in members and v not in members},
                 "outputs": {v for u, v in pairs if v in members and u not in members}
                 | ({top} if top in members else set()),
                 "incident": [(u, v) for u, v in pairs if u in members or v in members]}
        if group["outputs"] != {head}:
            raise Refused("region of %s has exits other than its head" % source.name(head))
        out.append(group)
    return out


def level4(source, d, item, node_ids):
    types, body = source.roots(d)
    rows = []
    for e in source.under(types + body):
        name = source.used_name(e)
        rows.append({"id": e, "kind": KINDS[source.ix.expr(e)[0]], "children": source.portable.children(e),
                     "name": None if name is None else source.ix.name_full(name),
                     "declaration": None if name is None else node_ids.get(source.decl_of.get(name))})
    item = item or {}
    moves = item.get("moves")
    if moves is not None:
        goals = item.get("goals_before") or []
        moves = [{"move": m.get("move"), "line": m.get("line"),
                  "goal_before": goals[k] if k < len(goals) else None} for k, m in enumerate(moves)]
    return {"source": item.get("source"), "kernel_term": item.get("kernel_term"), "axioms": item.get("axioms"),
            "moves": moves, "statement_roots": types, "proof_roots": body, "rows": rows}


def build(index_dir, export=None):
    ix = IR.Index(index_dir)                       # checks every file against the manifest
    source = Source(ix)
    with open(LADDER_DATA, "rb") as f:
        ladder = json.loads(f.read().decode("utf-8"))
    with open(MODULE_LIST, encoding="utf-8") as f:
        module = [line.strip() for line in f if line.strip() and not line.startswith("#")]
    items = {i["full_name"]: i for i in ladder["items"]}
    found = ix.find_names(sorted(set(module) | set(items)))
    missing = sorted((set(module) | set(items)) - set(found))
    if missing:
        raise Refused("the index lacks %s" % ", ".join(missing[:5]))
    row_of = {full: source.decl_of[i] for full, i in found.items()}
    status = check_status(ladder)
    module_rows = {row_of[n] for n in module}
    item_of = {row_of[full]: item for full, item in items.items()}
    theorems = sorted(row_of[i["full_name"]] for i in ladder["items"] if i["kind"] == "theorem")

    rows, uses = inventory(source, theorems, module_rows)
    node_ids = {d: "d:%d" % d for d in rows}
    eid = lambda u, v: "e:%d:%d" % (u, v)  # noqa: E731
    name_to_row = {source.name(d): d for d in rows}
    constants = {ix.name_full(c): c for d in rows for c in source.constants(d)}

    # one walk per selectable target
    walks = {}
    for t in theorems:
        walks[t] = PF.Paths(ix, source.name(t))
    reached_any = set().union(*[set(w.depth) for w in walks.values()])

    receipts = {}

    def keep(receipt):
        receipts[receipt["line"]] = receipt
        return receipt["id"]

    reading = {}
    for d in rows:
        walk = RL.ReadingList(ix, source.name(d))
        listed, _ = walk.split()
        reading[d] = sorted(name_to_row[n] for n, _, _ in listed)

    nodes = []
    for d in rows:
        names = [ix.name_full(c) for c in source.constants(d)]
        mine = [n in module for n in names]
        if any(mine) != all(mine):
            raise Refused("a block is partly in the ladder module: %s" % names[0])
        ladder_node, item = d in module_rows, item_of.get(d)
        nodes.append({
            "id": node_ids[d], "name": source.name(d), "kind": IR.DECL_KINDS[ix.decl(d)[0]],
            "origin": "ladder" if ladder_node else "library",
            "source_line": item.get("line") if item else None,
            "statement": item.get("statement_src") if item else None,
            "notation": None,
            "status": status if ladder_node else None,
            "receipts": [keep(source.decl_receipt(d))] if d in reached_any else None,
            "expression": level4(source, d, item, node_ids) if ladder_node else None,
        })

    edges = []
    for u in rows:
        for v in uses[u]:
            via, text, e = edge(source, u, v)
            got = None
            if u in reached_any:
                got = sorted({keep(source.expr_receipt(e)), keep(source.decl_receipt(u))})
            edges.append({"id": eid(u, v), "from": node_ids[u], "to": node_ids[v], "kind": "uses",
                          "via": via, "witness": text, "receipts": got})
    edge_ids = {x["id"] for x in edges}

    groups, views = [], []
    theorem_rows = {row_of[i["full_name"]] for i in ladder["items"] if i["kind"] == "theorem"}
    for t in theorems:
        walk = walks[t]
        reached = set(walk.depth)
        mine = []
        for g in region_rows(source, t, reached, uses):
            gid = "g:%d:%d" % (t, g["head"])
            mine.append(gid)
            groups.append({"id": gid, "head": node_ids[g["head"]],
                           "members": [node_ids[x] for x in sorted(g["members"])],
                           "inputs": [node_ids[x] for x in sorted(g["inputs"])],
                           "outputs": [node_ids[x] for x in sorted(g["outputs"])],
                           "incident_edges": [eid(u, v) for u, v in sorted(g["incident"])]})
        routes = PR.Paths(ix, source.name(t))
        routes.constant = constants.__getitem__    # the same ids, without a scan per call
        out_routes = {}
        for d in rows:
            if d not in reached:
                out_routes[node_ids[d]] = None
                continue
            raw = routes.route_ids(source.name(d))
            hop_rows = []
            for c in raw:
                if not hop_rows or hop_rows[-1] != source.decl_of[c]:
                    hop_rows.append(source.decl_of[c])
            hop_edges = [eid(hop_rows[k + 1], hop_rows[k]) for k in range(len(hop_rows) - 1)]
            if any(x not in edge_ids for x in hop_edges) or hop_rows[-1] != t:
                raise Refused("a route is not made of edges: %s" % source.name(d))
            folded, _ = routes.fold_route(raw, [None] * (len(raw) - 1))
            out_routes[node_ids[d]] = {"nodes": [node_ids[x] for x in hop_rows], "edges": hop_edges,
                                       "folded": [ix.name_full(c) for c in folded]}
        views.append({
            "id": node_ids[t],
            "hops": {node_ids[d]: walk.depth.get(d) for d in rows},
            "reached_excluding_target": len(reached) - 1,
            "required_ladder_theorems": len(reached & theorem_rows) - 1,
            "unreached_ladder_theorems": len(theorem_rows - reached),
            "groups": mine,
            "reading": {node_ids[d]: [node_ids[x] for x in reading[d]] for d in rows},
            "routes": out_routes,
        })

    meta = json.loads(ix.source["meta"])["meta"]
    tool_lines = ["%s %s" % (name, sha_file(path)) for name, path in
                  [("build_data.py", os.path.abspath(__file__)), ("ladder-module.txt", MODULE_LIST)]
                  + [(n, os.path.join(TOOLS, n)) for n in TOOL_FILES]]
    data = {
        "format": "pcs-microscope/0.1",
        "source": {
            "export_fingerprint": ix.source["sha256"],
            "index_fingerprint": ix.fingerprint,
            "tool_fingerprint": sha("\n".join(sorted(tool_lines)).encode()),
            "ladder_sha256": ladder.get("source_sha256"),
            "lean_version": ladder.get("lean_version"),
            "theorems": len(theorem_rows),
            "moves": sum(len(i.get("moves") or []) for i in ladder["items"] if i["kind"] == "theorem"),
            "exporter": "%s %s, export format %s" % (meta["exporter"]["name"], meta["exporter"]["version"],
                                                     meta["format"]["version"]),
        },
        "target": node_ids[row_of[TOP]],
        "nodes": nodes,
        "edges": edges,
        "groups": groups,
        "receipts": [receipts[k] for k in sorted(receipts)],
        "views": views,
        "translations": [],
    }
    validate(data, ix)
    if export:
        check_receipts(data, export)
    ix.close()
    return data


def validate(data, ix):
    """Refuse dangling or reversed references, and edges the index does not support."""
    def need(ok, what):
        if not ok:
            raise Refused(what)

    def table(rows):
        out = {r["id"]: r for r in rows}
        need(len(out) == len(rows), "a repeated id")
        return out

    nodes, edges, groups, receipts = (table(data[k]) for k in ("nodes", "edges", "groups", "receipts"))
    views = table(data["views"])

    def known(ids, where, what):
        for i in ids:
            need(i in where, "%s points at %s, which does not exist" % (what, i))

    known([data["target"]], views, "target")
    source = Source(ix)
    row = {}
    for i, n in nodes.items():
        d = int(i[2:])
        need(i.startswith("d:") and d < ix.counts["decl"] and source.name(d) == n["name"],
             "node %s is not that declaration" % i)
        row[i] = d
        known(n["receipts"] or [], receipts, "node " + i)
        for r in (n["expression"] or {}).get("rows") or []:
            if r["declaration"] is not None:
                known([r["declaration"]], nodes, "expression row")
    real = {}
    for i, e in edges.items():
        known([e["from"], e["to"]], nodes, "edge " + i)
        known(e["receipts"] or [], receipts, "edge " + i)
        u, v = row[e["from"]], row[e["to"]]
        if u not in real:
            real[u] = source.graph.uses(u)
        need(v in real[u], "edge %s: the export does not show that use" % i)
        need(i == "e:%d:%d" % (u, v), "edge %s is misnamed" % i)
    pairs = {(e["from"], e["to"]) for e in edges.values()}
    for i, g in groups.items():
        known([g["head"]] + g["members"] + g["inputs"] + g["outputs"], nodes, "group " + i)
        known(g["incident_edges"], edges, "group " + i)
    for i, v in views.items():
        known([i] + list(v["hops"]), nodes, "view " + i)
        known(v["groups"], groups, "view " + i)
        reach = {n for n, h in v["hops"].items() if h is not None}
        for gid in v["groups"]:
            g, members = groups[gid], set(groups[gid]["members"])
            exits = {b for a, b in pairs if a in reach and a not in members and b in members}
            exits |= {i} & members
            need(g["head"] in members and exits == {g["head"]} == set(g["outputs"]),
                 "group %s has an exit other than its head" % gid)
        for start, r in v["routes"].items():
            known([start], nodes, "route")
            if r is None:
                continue
            known(r["nodes"], nodes, "route")
            known(r["edges"], edges, "route")
            need(r["nodes"][0] == start and r["nodes"][-1] == i and len(r["nodes"]) == len(r["edges"]) + 1,
                 "route from %s is broken" % start)
            for k, eid in enumerate(r["edges"]):
                need(edges[eid]["from"] == r["nodes"][k + 1] and edges[eid]["to"] == r["nodes"][k],
                     "route from %s runs the wrong way at %s" % (start, eid))


def check_receipts(data, export):
    """Every receipt's SHA-256 is that line of the original export."""
    wanted = {r["line"]: r["sha256"] for r in data["receipts"]}
    whole, left = hashlib.sha256(), len(wanted)
    with open(export, "rb") as f:
        for number, line in enumerate(f):
            whole.update(line)
            if number in wanted:
                if sha(line) != wanted[number]:
                    raise Refused("receipt for line %d does not match the export" % number)
                left -= 1
    if left or whole.hexdigest() != data["source"]["export_fingerprint"]:
        raise Refused("the export is not the one this index was built from")


def write(data, out, stem="ladder"):
    os.makedirs(out, exist_ok=True)
    text = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
    with open(os.path.join(out, stem + ".json"), "wb") as f:
        f.write((text + "\n").encode("utf-8"))
    with open(os.path.join(out, stem + ".js"), "wb") as f:
        f.write(("window.MICROSCOPE_DATA = " + text + ";\n").encode("utf-8"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--index", default=DEFAULT_INDEX)
    ap.add_argument("--export", help="the original export, to check every receipt against it")
    ap.add_argument("--out", default=os.path.join(HERE, "data"))
    chain = ap.add_argument_group("a chain of a large index (chain_data.py)")
    chain.add_argument("--roots", help="the list of roots; the first is the top")
    chain.add_argument("--sources", help="a git copy of the sources with the pinned commit as `pinned`")
    chain.add_argument("--modules", help="constant<TAB>module, one a line")
    chain.add_argument("--mathlib", help="the one Mathlib file a root comes from")
    a = ap.parse_args(argv)
    if a.roots:
        if not (a.sources and a.modules and a.mathlib and a.index != DEFAULT_INDEX):
            ap.error("--roots needs --index, --sources, --modules and --mathlib")
        import chain_data
        try:
            data = chain_data.build_chain(a.index, a.roots, a.sources, a.modules, a.mathlib, a.export,
                                          log=lambda text: print(text, flush=True))
        except (Refused, IR.BadIndex) as e:
            sys.stderr.write("REFUSED: %s\n" % e)
            return 2
        write(data, a.out, "rh-main-chain")
        print("%d nodes, %d edges, %d receipts" % (len(data["nodes"]), len(data["edges"]), len(data["receipts"])))
        return 0
    try:
        data = build(a.index, a.export)
    except (Refused, IR.BadIndex) as e:
        sys.stderr.write("REFUSED: %s\n" % e)
        return 2
    write(data, a.out)
    v = next(v for v in data["views"] if v["id"] == data["target"])
    print("%d nodes, %d edges, %d regions, %d receipts, %d targets" % (
        len(data["nodes"]), len(data["edges"]), len(data["groups"]), len(data["receipts"]), len(data["views"])))
    print("%s: reaches %d declarations not counting itself; ladder theorems needed %d, not needed %d; "
          "%d theorems and %d moves in the source" % (
              TOP, v["reached_excluding_target"], v["required_ladder_theorems"], v["unreached_ladder_theorems"],
              data["source"]["theorems"], data["source"]["moves"]))
    return 0


if __name__ == "__main__":
    sys.modules.setdefault("build_data", sys.modules[__name__])   # chain_data imports this file: one copy
    sys.exit(main())
