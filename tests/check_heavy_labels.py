#!/usr/bin/env python3
"""tools/heavy_labels.py and tools/lean_statement.py on a tiny made-up export, spine tree, Lean file and pin
results: a declaration with an outside label and a literature pointer, one with only its own docstring, a row
that names a region, a pin that did not hold; and the exact statement of a declaration with a `let` and a
default value before its `:=`.

    python -I tests/check_heavy_labels.py
"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(os.path.dirname(HERE), "tools")
sys.path.insert(0, HERE)
sys.path.insert(0, TOOLS)
import tiny_export  # noqa: E402

failures = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        failures.append(what)


LEAN = '''namespace N                                  -- 1
                                             -- 2
/-- The first: it goes on                    -- 3
to a second line. -/
@[simp]
theorem first (n : Nat := 0) :
    let m := n
    m = n := by
  rfl

/-- Only mine. -/
private theorem second : True := trivial

def third : Nat → Nat
  | n => n
end N
'''


def numbered(x, pre, n):
    """a numeric name part, as in `_private.Some.File.0.N.second`"""
    key = pre + (n,)
    if key not in x.names:
        p = x.name(pre)
        x.names[key] = len(x.names)
        x.put({"in": x.names[key], "num": {"i": n, "pre": p}})


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # it prints Lean text; a redirected Windows output is not UTF-8
    try:
        import lean_statement as LS
    except ImportError as e:
        check(False, "tools/lean_statement.py imports (%s)" % e)
        print("%d failure(s)" % len(failures))
        return 1
    got = LS.find(LEAN, "Some/File.lean", "N.first")
    check(got["statement"].startswith("theorem first (n : Nat := 0) :") and got["statement"].endswith("m = n :=")
          and got["statement_lines"] == [6, 8],
          "the header runs to the `:=` of the declaration, past a default value and a `let`: %r %s"
          % (got["statement"], got["statement_lines"]))
    check(got["docstring"].startswith("/-- The first") and got["docstring"].endswith("second line. -/")
          and got["docstring_lines"] == [3, 4], "with its docstring and lines: %s" % got["docstring_lines"])
    got = LS.find(LEAN, "Some/File.lean", "_private.Some.File.0.N.second")
    check(got["statement"] == "private theorem second : True :=" and got["docstring"] == "/-- Only mine. -/",
          "a private declaration, found by its printed name: %r" % got["statement"])
    got = LS.find(LEAN, "Some/File.lean", "N.third")
    check(got["statement"] == "def third : Nat → Nat" and got["docstring"] is None,
          "a definition by patterns stops before the first pattern: %r" % got["statement"])
    check(LS.find(LEAN, "Some/File.lean", "N.absent") is None, "an absent name is not found")

    with tempfile.TemporaryDirectory() as tmp:
        x = tiny_export.Export()
        x.axiom("True", x.prop())
        x.axiom("True.intro", x.const("True"))
        true, intro = x.const("True"), x.const("True.intro")
        second_name = ("_private", "Some", "File", 0, "N", "second")
        numbered(x, ("_private", "Some", "File"), 0)
        x.thm(second_name, true, intro)
        x.thm(("N", "first"), true, x.const(second_name))
        x.thm(("top",), true, x.const(("N", "first")))
        index = x.build(tmp)
        tree = os.path.join(tmp, "tree.md")
        subprocess.run([sys.executable, "-I", "-X", "utf8", os.path.join(TOOLS, "spine.py"), index, "top", "--md",
                        tree, "--tree"], capture_output=True, check=True)
        src = os.path.join(tmp, "File.lean")
        with open(src, "w", encoding="utf-8", newline="\n") as f:
            f.write(LEAN)
        lean_url = "https://github.com/a/b/blob/c/src/Some/File.lean"

        def pin(url, verdict="match", kind="lines"):
            return {"url": url, "base": url.split("#")[0], "kind": kind, "written": [3, 4], "fragment": None,
                    "verdict": verdict, "differs": []}

        def row(decl, source, label, p, group="Docs"):
            return {"report_line": 1, "group": group, "declaration": decl, "source": source, "label": label,
                    "pins": [p], "verdict": p["verdict"]}

        pins = {"report_sha256": "0" * 64, "hashes": [], "rows": [
            row("`N.first`", "a declaration docstring", "The first", pin(lean_url)),
            row("`N.first`", "a guide", "first things", pin("https://example.org/GUIDE.md")),
            row("`N.first`", "a REFERENCES.md", "Someone", pin("https://example.org/REFERENCES.md"), "Literature pointers"),
            row("`N.first`", "a guide", "not there", pin("https://example.org/GUIDE.md", "not found")),
            row("`_private.Some.File.0.N.second`", "a declaration docstring", "Only mine.", pin(lean_url)),
            row("The first region", "a paper", "somewhere", dict(pin("https://example.org/GUIDE.md#L2"),
                written=[5, 5], fragment=[2, 2], pin_disagrees_with_its_url=True))]}
        config = {"urls": [{"prefix": lean_url, "file": src}], "hashes": {}}
        paths = {n: os.path.join(tmp, n) for n in ("pins.json", "sources.json", "out.json", "out.md")}
        for name, value in (("pins.json", pins), ("sources.json", config)):
            with open(paths[name], "w", encoding="utf-8") as f:
                json.dump(value, f)
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", os.path.join(TOOLS, "heavy_labels.py"),
                            paths["pins.json"], paths["sources.json"], "--index", index, "--tree", tree, "--out",
                            paths["out.json"], "--md", paths["out.md"]], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        check(r.returncode == 0, "the placement runs %s" % r.stderr[-800:])
        if r.returncode:
            print("%d failure(s)" % len(failures))
            return 1
        with open(paths["out.json"], encoding="utf-8") as f:
            res = json.load(f)
        with open(paths["out.md"], encoding="utf-8") as f:
            md = f.read()
        d = {x["declaration"]: x for x in res["declarations"]}
        first, second = d["N.first"], d["_private.Some.File.0.N.second"]
        check((first["region"], first["depth"], first["immediate_dominator"], first["on_trunk"]) == (3, 1, "top", True),
              "placed from the tree: %s" % {k: first.get(k) for k in ("region", "depth", "immediate_dominator")})
        check([e["label"] for e in first["labels"]] == ["The first", "first things"]
              and [e["label"] for e in first["literature"]] == ["Someone"] and first["external_label"] is True,
              "held labels only, literature apart: %s" % first)
        check(second["in_cone"] and second["external_label"] is False and second["docstring"] == "/-- Only mine. -/",
              "only its own docstring: %s" % second)
        check([x["declaration"] for x in res["region_rows"]] == ["The first region"], "a region row is not placed")
        check("written line 5" in md and "[link goes to line 2](https://example.org/GUIDE.md#L2)" in md,
              "a held pin whose link goes elsewhere shows both, apart")
        check(md.startswith("Descriptive. Labels and citations are their authors'; this file only places them on our map.\n")
              and "no external label found" in md and "not there" not in md.split("## The pin check")[0],
              "the report's first line, the words for no outside label, and no unheld label among the placed")
    print("%d failure(s)" % len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
