"""A very small writer of lean4export (format 3.1.0) files, for fixtures. Nothing here is type-correct Lean;
the shelf's index only checks the file format. A name is a tuple of its parts, so ("A", "b.c") and
("A", "b", "c") are different names that print alike."""
import json
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Export:
    def __init__(self):
        self.lines = ['{"meta":{"format":{"version":"3.1.0"}}}']
        self.names = {(): 0}
        self.n_expr = 0
        self.memo = {}
        self.level1 = None

    def put(self, obj):
        self.lines.append(json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False))

    def name(self, parts):
        if isinstance(parts, str):
            parts = tuple(parts.split("."))
        if parts not in self.names:
            pre = self.name(parts[:-1])
            self.names[parts] = len(self.names)
            self.put({"in": self.names[parts], "str": {"pre": pre, "str": parts[-1]}})
        return self.names[parts]

    def expr(self, key, body):
        if key not in self.memo:
            self.memo[key] = self.n_expr
            self.put(dict(body, ie=self.n_expr))
            self.n_expr += 1
        return self.memo[key]

    def bvar(self, i):
        return self.expr(("b", i), {"bvar": i})

    def prop(self):
        return self.expr(("s", 0), {"sort": 0})

    def type_(self):
        if self.level1 is None:
            self.level1 = 1
            self.put({"il": 1, "succ": 0})
        return self.expr(("s", 1), {"sort": 1})

    def const(self, parts):
        n = self.name(parts)
        return self.expr(("c", n), {"const": {"name": n, "us": []}})

    def app(self, f, a):
        return self.expr(("a", f, a), {"app": {"arg": a, "fn": f}})

    def _bind(self, kind, dom, body):
        n = self.name(("x",))
        return self.expr((kind, dom, body), {kind: {"binderInfo": "default", "body": body, "name": n, "type": dom}})

    def lam(self, dom, body):
        return self._bind("lam", dom, body)

    def pi(self, dom, body):
        return self._bind("forallE", dom, body)

    def proj(self, struct, idx, e):
        n = self.name(struct)
        return self.expr(("p", n, idx, e), {"proj": {"idx": idx, "struct": e, "typeName": n}})

    def let(self, typ, value, body):
        n = self.name(("copy",))
        return self.expr(("l", typ, value, body),
                         {"letE": {"body": body, "name": n, "nondep": False, "type": typ, "value": value}})

    def axiom(self, parts, typ):
        self.put({"axiom": {"isUnsafe": False, "levelParams": [], "name": self.name(parts), "type": typ}})

    def thm(self, parts, typ, value):
        n = self.name(parts)
        self.put({"thm": {"all": [n], "levelParams": [], "name": n, "type": typ, "value": value}})

    def build(self, folder):
        export, index = os.path.join(folder, "tiny.ndjson"), os.path.join(folder, "index")
        with open(export, "w", encoding="utf-8", newline="\n") as f:
            f.write("".join(line + "\n" for line in self.lines))
        r = subprocess.run([sys.executable, "-I", os.path.join(REPO, "tools", "index_build.py"),
                            "--export", export, "--out", index], capture_output=True, text=True)
        if r.returncode:
            raise SystemExit("index_build refused the fixture: %s" % (r.stderr or r.stdout)[-600:])
        return index
