"""Map an export: declarations by kind, own pieces, and the exact lines (bricks)
that build one declaration's statement, printed as an indented tree."""
import json, sys
from collections import Counter
path, target = sys.argv[1], sys.argv[2]
names, levels, exprs, decls = {0: ""}, {0: "0"}, {}, {}
lines = {}
KINDS = ("thm", "def", "axiom", "opaque", "quot", "inductive")
with open(path, encoding="utf-8") as f:
    for ln, raw in enumerate(f, 1):
        o = json.loads(raw)
        if "in" in o:
            body = o.get("str") or o.get("num")
            pre = names[body["pre"]]
            comp = body.get("str", body.get("i"))
            names[o["in"]] = f"{pre}.{comp}" if pre else f"{comp}"
            lines[("in", o["in"])] = (ln, raw.strip())
        elif "il" in o:
            levels[o["il"]] = o; lines[("il", o["il"])] = (ln, raw.strip())
        elif "ie" in o:
            exprs[o["ie"]] = o; lines[("ie", o["ie"])] = (ln, raw.strip())
        else:
            for k in KINDS:
                if k in o:
                    decls.setdefault(k, []).append((ln, o[k]))
count = Counter({k: len(v) for k, v in decls.items()})
print("declarations by kind:", dict(count), "total", sum(count.values()))
def dname(k, b):
    if k == "inductive":
        return names[b["types"][0]["name"]]
    return names[b["name"]]
own = sorted(dname(k, b) for k, v in decls.items() for _, b in v if dname(k, b).startswith("Sample."))
print("own (Sample.*) declarations:", len(own), own)
tln, tk, tb = next((ln, k, b) for k, v in decls.items() for ln, b in v if dname(k, b) == target)
print(f"\n{target}: {tk} on line {tln}; statement root = expression {tb['type']}" +
      (f"; proof root = expression {tb['value']}" if 'value' in tb else ""))
def reach(root):
    seen, st = set(), [root]
    while st:
        e = st.pop()
        if e in seen: continue
        seen.add(e); o = exprs[e]
        for key in ("app", "lam", "forallE", "letE", "mdata", "proj"):
            if key in o:
                for kk in ("fn", "arg", "type", "body", "value", "expr", "struct"):
                    if kk in o[key]: st.append(o[key][kk])
    return seen
print("bricks (expression lines) under the statement:", len(reach(tb["type"])))
if "value" in tb: print("bricks under the proof:", len(reach(tb["value"])))
def show(e, depth, out, bvars):
    o = exprs[e]; ln = lines[("ie", e)][0]; pad = "  " * depth
    if "forallE" in o:
        b = o["forallE"]; nm = names[b["name"]]
        out.append(f"{pad}L{ln} ie{e}: for all `{nm}` of type ...  (forallE)"); show(b["type"], depth+1, out, bvars); show(b["body"], depth+1, out, [nm]+bvars)
    elif "lam" in o:
        b = o["lam"]; nm = names[b["name"]]
        out.append(f"{pad}L{ln} ie{e}: function of `{nm}`  (lam)"); show(b["type"], depth+1, out, bvars); show(b["body"], depth+1, out, [nm]+bvars)
    elif "app" in o:
        out.append(f"{pad}L{ln} ie{e}: apply ... to ...  (app)"); show(o["app"]["fn"], depth+1, out, bvars); show(o["app"]["arg"], depth+1, out, bvars)
    elif "const" in o:
        out.append(f"{pad}L{ln} ie{e}: the constant `{names[o['const']['name']]}`  (const)")
    elif "bvar" in o:
        i = o["bvar"]; out.append(f"{pad}L{ln} ie{e}: bound variable #{i} = `{bvars[i] if i < len(bvars) else '?'}`  (bvar)")
    elif "sort" in o:
        out.append(f"{pad}L{ln} ie{e}: a universe (Sort)  (sort)")
    elif "natVal" in o:
        out.append(f"{pad}L{ln} ie{e}: the number {o['natVal']}  (natVal)")
    else:
        out.append(f"{pad}L{ln} ie{e}: {list(o)}")
out = []; show(tb["type"], 0, out, [])
print("\nThe statement, brick by brick (L = line number in the export):")
print("\n".join(out))
print("\nRaw lines for the first few bricks:")
for e in sorted(reach(tb["type"]))[-6:]:
    print(" ", lines[("ie", e)][0], lines[("ie", e)][1])
print(" ", tln, "(the declaration line itself):", json.dumps({tk: {k: tb[k] for k in ('name','type') if k in tb}}))
