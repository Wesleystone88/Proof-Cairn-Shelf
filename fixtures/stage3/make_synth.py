"""Deterministic synthetic lean4export (3.1.0-style) export with known answers.

    python -I make_synth.py OUT.ndjson TRUTH.json [--decls N] [--seed S] [--forge-dup]

What it contains, all written with sorted keys and compact JSON like the real
export:
  * names (string and numeric components, some non-ASCII), level lines;
  * expressions of every kind the real export uses (sort, bvar, const, app,
    lam, forallE, letE, proj, mdata, natVal literals), shared between
    declarations, with some very deep chains;
  * three target structures (Syn.S1, Syn.S2, Syn.Deep.S3) with accessor
    definitions, recursors and own helper declarations, including fields that
    have NO accessor (asked for as "#i");
  * a non-target structure whose accessor is used everywhere (noise);
  * "carrier" inductive types whose constructor types and recursor rules use
    target fields (statement roots and proof roots of an inductive block);
  * theorems, definitions, opaques, axioms and a quotient entry; some open
    target fields in their proofs, some only in their statements, through the
    accessor applied, the accessor unapplied, or a raw projection;
  * a declaration inside one target structure's namespace that opens another
    target's field (must NOT be reported: it counts as the structures' own).

The true answer for every target field is computed here, by bookkeeping that
is independent of tools/lean_stream.py, and written to TRUTH.json.
"""
import argparse
import hashlib
import json
import random


def dumps(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


class Gen:
    def __init__(self, seed, first_ie=1):
        self.r = random.Random(seed)
        self.out = []
        self.ie = first_ie - 1    # lean4export numbers expressions from 0
        self.inn = 0
        self.il = 0
        self.fullnames = {0: ""}
        self.mask = {}            # expr id -> set of target keys it contains
        self.pool = []            # recent expression ids for sharing
        self.truth = {}           # target key -> {"proof": set(), "stmt": set()}
        self.by_kind = {}
        self.own_prefixes = []
        self.const_target = {}    # name id -> target key
        self.proj_target = {}     # (struct id, idx) -> target key

    # ---------------------------------------------------------------- emit
    def emit(self, obj):
        self.out.append(dumps(obj))

    def name(self, pre, s):
        self.inn += 1
        self.emit({"in": self.inn, "str": {"pre": pre, "str": s}})
        self.fullnames[self.inn] = (self.fullnames[pre] + "." + s) if pre else s
        return self.inn

    def name_num(self, pre, i):
        self.inn += 1
        self.emit({"in": self.inn, "num": {"i": i, "pre": pre}})
        self.fullnames[self.inn] = (self.fullnames[pre] + "." + str(i)) if pre else str(i)
        return self.inn

    def path(self, parts, root=0):
        n = root
        for p in parts:
            n = self.name(n, p)
        return n

    def level(self, param_name):
        self.il += 1
        self.emit({"il": self.il, "param": param_name})

    def expr(self, kind, body, children=(), selfkey=None):
        self.ie += 1
        obj = {"ie": self.ie}
        if kind == "bvar":
            obj = {"bvar": body, "ie": self.ie}
        elif kind == "sort":
            obj = {"ie": self.ie, "sort": body}
        elif kind == "natVal":
            obj = {"ie": self.ie, "natVal": body}
        else:
            obj[kind] = body
        self.emit(obj)
        m = set()
        for c in children:
            m |= self.mask.get(c, set())
        if selfkey is not None:
            m.add(selfkey)
        if m:
            self.mask[self.ie] = m
        self.pool.append(self.ie)
        if len(self.pool) > 400:
            self.pool = self.pool[-200:]
        return self.ie

    def sort(self):
        return self.expr("sort", 0)

    def bvar(self, k=0):
        return self.expr("bvar", k)

    def const(self, n):
        return self.expr("const", {"name": n, "us": []}, (), self.const_target.get(n))

    def app(self, f, a):
        return self.expr("app", {"arg": a, "fn": f}, (f, a))

    def lam(self, nm, ty, body, bi="default"):
        return self.expr("lam", {"binderInfo": bi, "body": body, "name": nm, "type": ty}, (ty, body))

    def forall(self, nm, ty, body, bi="default"):
        return self.expr("forallE", {"binderInfo": bi, "body": body, "name": nm, "type": ty}, (ty, body))

    def let(self, nm, ty, val, body):
        return self.expr("letE", {"body": body, "name": nm, "nondep": False, "type": ty,
                                  "value": val}, (ty, val, body))

    def proj(self, sid, idx, s):
        return self.expr("proj", {"idx": idx, "struct": s, "typeName": sid}, (s,),
                         self.proj_target.get((sid, idx)))

    def mdata(self, e):
        return self.expr("mdata", {"data": {"syn": self.r.randint(0, 9)}, "expr": e}, (e,))

    def natlit(self):
        return self.expr("natVal", str(self.r.randint(0, 10 ** 12)))

    # ------------------------------------------------------------ decls
    def is_own(self, full):
        return any(full == p or full.startswith(p + ".") for p in self.own_prefixes)

    def record(self, nid, kind, troots, vroots):
        full = self.fullnames[nid]
        self.by_kind[kind] = self.by_kind.get(kind, 0) + 1
        if self.is_own(full):
            return
        tm, vm = set(), set()
        for r in troots:
            tm |= self.mask.get(r, set())
        for r in vroots:
            vm |= self.mask.get(r, set())
        for key in vm:
            self.truth.setdefault(key, {"proof": set(), "stmt": set()})["proof"].add(full)
        for key in tm - vm:
            self.truth.setdefault(key, {"proof": set(), "stmt": set()})["stmt"].add(full)

    def thm(self, nid, ty, val):
        self.emit({"thm": {"all": [nid], "levelParams": [], "name": nid, "type": ty, "value": val}})
        self.record(nid, "thm", [ty], [val])

    def defn(self, nid, ty, val):
        self.emit({"def": {"all": [nid], "hints": {"regular": 1}, "levelParams": [], "name": nid,
                           "safety": "safe", "type": ty, "value": val}})
        self.record(nid, "def", [ty], [val])

    def opaque(self, nid, ty, val):
        self.emit({"opaque": {"all": [nid], "isUnsafe": False, "levelParams": [], "name": nid,
                              "type": ty, "value": val}})
        self.record(nid, "opaque", [ty], [val])

    def axiom(self, nid, ty):
        self.emit({"axiom": {"isUnsafe": False, "levelParams": [], "name": nid, "type": ty}})
        self.record(nid, "axiom", [ty], [])

    def quot(self, nid, ty):
        self.emit({"quot": {"kind": "type", "levelParams": [], "name": nid, "type": ty}})
        self.record(nid, "quot", [ty], [])

    def inductive(self, tname, ttype, ctors, recs):
        """ctors: [(name, type, nfields)]; recs: [(name, type, [rhs...])]"""
        body = {
            "ctors": [{"cidx": i, "induct": tname, "isUnsafe": False, "levelParams": [], "name": c,
                       "numFields": nf, "numParams": 0, "type": ct}
                      for i, (c, ct, nf) in enumerate(ctors)],
            "recs": [{"all": [tname], "isUnsafe": False, "k": False, "levelParams": [], "name": rn,
                      "numIndices": 0, "numMinors": len(ctors), "numMotives": 1, "numParams": 0,
                      "rules": [{"ctor": ctors[min(k, len(ctors) - 1)][0],
                                 "nfields": ctors[min(k, len(ctors) - 1)][2], "rhs": rhs}
                                for k, rhs in enumerate(rhss)], "type": rt}
                     for rn, rt, rhss in recs],
            "types": [{"all": [tname], "ctors": [c for c, _, _ in ctors], "isRec": False,
                       "isReflexive": False, "isUnsafe": False, "levelParams": [], "name": tname,
                       "numIndices": 0, "numNested": 0, "numParams": 0, "type": ttype}]}
        self.emit({"inductive": body})
        troots = [ttype] + [ct for _, ct, _ in ctors] + [rt for _, rt, _ in recs]
        vroots = [rhs for _, _, rhss in recs for rhs in rhss]
        self.record(tname, "inductive", troots, vroots)

    # ------------------------------------------------------------- terms
    def term(self, size, base, plant=()):
        """A random term of about `size` nodes; `plant` is a list of target
        occurrence builders to embed somewhere inside."""
        r = self.r
        leaves = [base[0], base[1]]
        nodes = []
        plant = list(plant)
        for _ in range(max(2, size)):
            roll = r.random()
            if plant and roll < 0.15:
                nodes.append(plant.pop()())
                continue
            if self.pool and roll < 0.25:
                nodes.append(r.choice(self.pool))
                continue
            pick = r.random()
            if pick < 0.2 or not nodes:
                nodes.append(r.choice([self.bvar(r.randint(0, 3)), self.sort(), r.choice(leaves),
                                       self.natlit()]))
            elif pick < 0.55:
                nodes.append(self.app(r.choice(nodes + leaves), r.choice(nodes + leaves)))
            elif pick < 0.7:
                nodes.append(self.lam(base[2], r.choice(nodes + leaves), r.choice(nodes)))
            elif pick < 0.85:
                nodes.append(self.forall(base[2], r.choice(nodes + leaves), r.choice(nodes)))
            elif pick < 0.93:
                nodes.append(self.let(base[2], r.choice(nodes + leaves), r.choice(nodes + leaves),
                                      r.choice(nodes)))
            else:
                nodes.append(self.mdata(r.choice(nodes)))
        while plant:
            nodes.append(plant.pop()())
        # fold everything into one root so every planted node is reachable
        root = nodes[0]
        for nd in nodes[1:]:
            root = self.app(root, nd)
        return root

    def deep(self, depth, base, inner):
        e = inner
        for _ in range(depth):
            e = self.lam(base[2], base[0], e) if self.r.random() < 0.5 else self.app(base[1], e)
        return e


def build(decls=2000, seed=1, forge_dup=False, first_ie=1):
    g = Gen(seed, first_ie)
    g.emit({"meta": {"exporter": {"name": "make_synth", "version": "1"},
                     "format": {"version": "3.1.0"}, "lean": {"githash": "", "version": ""}}})
    syn = g.name(0, "Syn")
    u = g.name(0, "u")
    g.level(u)
    nmx = g.name(0, "x")
    nself = g.name(0, "self")
    s0 = g.sort()
    nat = g.path(["Nat"])
    cnat = g.const(nat)
    base = (cnat, s0, nmx)

    # ---- structures: (namespace parts, field names; None = no accessor)
    specs = [(["S1"], ["geo", "lam", None, "what₂"]),
             (["S2"], ["Qp", "chr", "loc", "inK", "geo"]),
             (["Deep", "S3"], ["cols", None, "full"])]
    targets = []
    structs = []
    for parts, fields in specs:
        sid = g.path(parts, syn)
        full = g.fullnames[sid]
        g.own_prefixes.append(full)
        cs = g.const(sid)
        for i, f in enumerate(fields):
            key = (full, f if f else "#%d" % i, i)
            targets.append(key)
            g.proj_target[(sid, i)] = key
        # ctor type: forall fields, S
        ty = cs
        fnames = []
        for f in reversed([f or "_f%d" % i for i, f in enumerate(fields)]):
            fn = g.name(0, f)
            fnames.append(fn)
            ty = g.forall(fn, cnat, ty)
        mk = g.name(sid, "mk")
        rec = g.name(sid, "rec")
        rhs = g.lam(nmx, cs, g.bvar(0))
        g.inductive(sid, s0, [(mk, ty, len(fields))], [(rec, g.forall(nmx, cs, s0), [rhs])])
        acc = {}
        for i, f in enumerate(fields):
            if f is None:
                continue
            an = g.name(sid, f)
            g.const_target[an] = (full, f, i)
            acc[i] = an
            aty = g.forall(nself, cs, cnat)
            aval = g.lam(nself, cs, g.proj(sid, i, g.bvar(0)))
            g.defn(an, aty, aval)
        # own helpers: casesOn and a helper that opens ANOTHER structure's field later
        co = g.name(sid, "casesOn")
        g.defn(co, g.forall(nmx, cs, s0), g.lam(nmx, cs, g.app(g.const(rec), g.bvar(0))))
        structs.append((sid, full, fields, acc, cs))

    # ---- a non-target structure whose accessor is used everywhere (noise)
    oth = g.path(["Other"], syn)
    co = g.const(oth)
    om = g.name(oth, "mk")
    g.inductive(oth, s0, [(om, g.forall(nmx, cnat, co), 1)], [])
    ov = g.name(oth, "val")
    g.defn(ov, g.forall(nself, co, cnat), g.lam(nself, co, g.proj(oth, 0, g.bvar(0))))
    noise = g.const(ov)

    def opening(sid, i, acc, how):
        def mk():
            if how == "proj" or i not in acc:
                return g.proj(sid, i, g.bvar(g.r.randint(0, 3)))
            if how == "app":
                return g.app(g.const(acc[i]), g.bvar(0))
            return g.const(acc[i])
        return mk

    # ---- own helper in S1's namespace that opens S2.geo: must not be reported
    sid1, full1 = structs[0][0], structs[0][1]
    sid2, acc2 = structs[1][0], structs[1][3]
    hn = g.name(sid1, "helper")
    g.thm(hn, base[0], g.term(6, base, [opening(sid2, 4, acc2, "app")]))

    # ---- carrier inductives (non-target) using target fields
    for k in range(3):
        cn = g.path(["Carrier%d" % k], syn)
        cc = g.const(cn)
        sid, full, fields, acc, cs = structs[k % len(structs)]
        i = next(j for j in range(len(fields)) if fields[j] is not None)
        cty = g.forall(nmx, g.term(4, base, [opening(sid, i, acc, "app")]), cc)
        cmk = g.name(cn, "mk")
        crec = g.name(cn, "rec")
        rhss = [g.term(4, base, [opening(sid, i, acc, "proj")])] if k != 1 else [g.lam(nmx, cc, g.bvar(0))]
        g.inductive(cn, s0, [(cmk, cty, 1)], [(crec, g.forall(nmx, cc, s0), rhss)])

    # ---- declarations
    ns = [g.path(["Mod%d" % k], syn) for k in range(6)]
    uni = g.name(ns[0], "réel")
    numns = g.name_num(ns[1], 7)
    pref = [ns[k] for k in range(6)] + [uni, numns]
    flat = [(st[0], i, st[3]) for st in structs for i in range(len(st[2]))]
    for n in range(decls):
        nid = g.name(g.r.choice(pref), "d%d" % n if n % 97 else "_proof_%d" % n)
        kindr = g.r.random()
        plant_v, plant_t = [], []
        roll = g.r.random()
        if roll < 0.06:
            sid, i, acc = g.r.choice(flat)
            plant_v.append(opening(sid, i, acc, g.r.choice(["app", "bare", "proj"])))
        elif roll < 0.09:
            sid, i, acc = g.r.choice(flat)
            plant_t.append(opening(sid, i, acc, g.r.choice(["app", "proj"])))
        elif roll < 0.10:
            sid, i, acc = g.r.choice(flat)
            plant_v.append(opening(sid, i, acc, "app"))
            plant_t.append(opening(sid, i, acc, "app"))
        if g.r.random() < 0.2:
            plant_v.append(lambda: noise)
        size = g.r.randint(4, 40)
        ty = g.term(size // 2, base, plant_t)
        if kindr < 0.01:
            g.axiom(nid, ty)
            continue
        if kindr < 0.012:
            g.quot(nid, ty)
            continue
        val = g.term(size, base, plant_v)
        if g.r.random() < 0.02:
            val = g.deep(g.r.randint(200, 600), base, val)
        if kindr < 0.75:
            g.thm(nid, ty, val)
        elif kindr < 0.97:
            g.defn(nid, ty, val)
        else:
            g.opaque(nid, ty, val)

    if forge_dup:
        g.out.append(dumps({"ie": 5, "sort": 1}))

    data = ("\n".join(g.out) + "\n").encode("utf-8")
    truth = {"lines": len(g.out), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
             "declarations": sum(g.by_kind.values()), "by_kind": dict(sorted(g.by_kind.items())),
             "targets": [{"struct": s, "field": f, "idx": i,
                          "opened_in_proof": sorted(g.truth.get((s, f if f[0] != "#" else f, i),
                                                                {"proof": set()})["proof"]),
                          "statement_only": sorted(g.truth.get((s, f, i), {"stmt": set()})["stmt"])}
                         for s, f, i in targets]}
    return data, truth


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("truth")
    ap.add_argument("--decls", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--forge-dup", action="store_true")
    a = ap.parse_args()
    data, truth = build(a.decls, a.seed, a.forge_dup)
    with open(a.out, "wb") as f:
        f.write(data)
    with open(a.truth, "wb") as f:
        f.write(dumps(truth).encode("utf-8"))
    print("%d lines, %d bytes, sha256 %s" % (truth["lines"], truth["bytes"], truth["sha256"]))


if __name__ == "__main__":
    main()
