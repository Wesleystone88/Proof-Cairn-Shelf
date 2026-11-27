"""Statement fingerprint: the pin for a checked-sidecar translation (FRAMEWORK.md, Addendum 3).

    python -I fingerprint.py EXPORT.ndjson DECLARATION_NAME

Rebuilds the declaration's statement as a tree with constant names written out (not export
ids, which change from one export to the next) and prints the SHA-256 of its canonical JSON.
If the statement changes, the fingerprint changes, and any translation pinned to the old
fingerprint is stale. Bound-variable names are left out on purpose: renaming `n` to `m`
doesn't change what a statement says.
Handles the expression kinds that appear in the samples (app, const, bvar, forallE, lam,
sort, letE, proj, natVal, strVal); anything else stops it with an error, never a guess.
"""
import hashlib
import json
import sys

KINDS = ("thm", "def", "axiom", "opaque")


def load(path):
    names, levels, exprs, decls = {0: ""}, {}, {}, {}
    with open(path, encoding="utf-8") as f:
        for raw in f:
            o = json.loads(raw)
            if "in" in o:
                b = o.get("str") or o.get("num")
                pre = names[b["pre"]]
                comp = b.get("str", b.get("i"))
                names[o["in"]] = f"{pre}.{comp}" if pre else f"{comp}"
            elif "ie" in o:
                exprs[o["ie"]] = o
            else:
                for k in KINDS:
                    if k in o:
                        decls[names[o[k]["name"]]] = o[k]
    return names, exprs, decls


def tree(e, names, exprs):
    o = exprs[e]
    if "app" in o:
        return ["app", tree(o["app"]["fn"], names, exprs), tree(o["app"]["arg"], names, exprs)]
    if "const" in o:
        return ["const", names[o["const"]["name"]], len(o["const"]["us"])]
    if "bvar" in o:
        return ["bvar", o["bvar"]]
    if "forallE" in o:
        b = o["forallE"]
        return ["forall", b["binderInfo"], tree(b["type"], names, exprs), tree(b["body"], names, exprs)]
    if "lam" in o:
        b = o["lam"]
        return ["lam", b["binderInfo"], tree(b["type"], names, exprs), tree(b["body"], names, exprs)]
    if "letE" in o:
        b = o["letE"]
        return ["let", tree(b["type"], names, exprs), tree(b["value"], names, exprs), tree(b["body"], names, exprs)]
    if "proj" in o:
        b = o["proj"]
        return ["proj", names[b["typeName"]], b["idx"], tree(b["struct"], names, exprs)]
    if "sort" in o:
        return ["sort"]
    if "natVal" in o:
        return ["nat", o["natVal"]]
    if "strVal" in o:
        return ["str", o["strVal"]]
    raise SystemExit("unsupported expression kind: %s" % sorted(o))


def main():
    path, name = sys.argv[1], sys.argv[2]
    names, exprs, decls = load(path)
    if name not in decls:
        raise SystemExit("no theorem/definition named %s" % name)
    canon = json.dumps(tree(decls[name]["type"], names, exprs), separators=(",", ":"), ensure_ascii=False)
    print(hashlib.sha256(canon.encode("utf-8")).hexdigest(), name)


if __name__ == "__main__":
    main()
