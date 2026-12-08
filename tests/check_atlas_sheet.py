#!/usr/bin/env python3
"""tools/atlas_sheet.py on a made-up atlas. The control: a name that IS declared, but in a different file from
the one the node list gives, must be reported as a miss.

    python -I tests/check_atlas_sheet.py
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(REPO, "tools", "atlas_sheet.py")

A = """namespace Demo
/-- the right file -/
theorem here_it_is (n : Nat) (h : n = (let m := n; m)) :
    n = n := rfl
-- theorem only_in_a_comment : True := trivial
theorem longer_moved_away : True := trivial
end Demo
"""
B = """namespace Demo
variable (n : Nat)
private lemma moved_away : True := trivial
end Demo
"""
M = """instance enough : Inhabited Nat := ⟨0⟩
"""
NODES = ("here_it_is\tsrc/A.lean\n"
         "moved_away\tsrc/A.lean\n"
         "only_in_a_comment\tsrc/A.lean\n"
         "enough\t-\n")
ATLAS = """# made up

## 1. First

| Node | What the source states and uses |
|---|---|
| [Here](https://x/blob/p/grh/src/A.lean#L1-L9) | \\(|n|=n\\) holds. |

## 2. Second

Note.

| Side root / region | Input → mathematical output | Where to place it when reading |
|---|---|---|
| [`Demo.enough`](https://x/blob/p/enough.lean#L1-L1) / 3 | Nat is inhabited. | Here. |

## 3. Third
"""


def blob(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))


def run(d):
    def git(*args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "core.autocrlf=false",
                        "-C", os.path.join(d, "sernau")] + list(args), capture_output=True, check=True)

    for name, text in (("A", A), ("B", B)):
        write(os.path.join(d, "sernau", "grh", "src", name + ".lean"), text)
        write(os.path.join(d, "community", "src", name + ".lean"), text)
    git("init", "-q")
    git("add", ".")
    git("commit", "-q", "-m", "fixture")
    write(os.path.join(d, "tree.txt"), "".join(
        "100644 blob %s\tsrc/%s.lean\n" % (blob(t.encode("utf-8")), n) for n, t in (("A", A), ("B", B))))
    write(os.path.join(d, "mathlib.lean"), M)
    write(os.path.join(d, "nodes.tsv"), NODES)
    write(os.path.join(d, "atlas.md"), ATLAS)
    args = [sys.executable, "-I", TOOL, os.path.join(d, "atlas.md"), os.path.join(d, "nodes.tsv"),
            "--sernau", os.path.join(d, "sernau"), "--ref", "HEAD",
            "--community", os.path.join(d, "community"), "--community-tree", os.path.join(d, "tree.txt"),
            "--mathlib", os.path.join(d, "mathlib.lean"), "--titles", "Here=here_it_is",
            "--md", os.path.join(d, "out.md"), "--json", os.path.join(d, "out.json")]
    return subprocess.run(args, capture_output=True)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    results = []

    def check(label, ok):
        results.append(ok)
        print("%s  %s" % ("PASS" if ok else "FAIL", label))

    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        p = run(d)
        if p.returncode or not os.path.exists(os.path.join(d, "out.json")):
            print(p.stderr.decode("utf-8", "replace")[-600:])
            check("the tool runs on the fixture", False)
        else:
            with open(os.path.join(d, "out.json"), encoding="utf-8") as f:
                got = json.load(f)
            with open(os.path.join(d, "out.md"), encoding="utf-8") as f:
                md = f.read()
            row = {r["name"]: r for r in got["rows"]}
            check("a name declared in its listed file is found", row["here_it_is"]["sernau"]["found"])
            check("CONTROL: a name declared in another file is a miss", not row["moved_away"]["sernau"]["found"])
            check("a name only in a comment is a miss", not row["only_in_a_comment"]["sernau"]["found"])
            check("the same misses at the community pin", [row[n]["community"]["found"] for n in
                  ("here_it_is", "moved_away", "only_in_a_comment")] == [True, False, False])
            check("the verdict is NOT HELD and names the miss", got["verdict"] == "NOT HELD"
                  and "moved_away" in md.split("## Misses")[1].split("\n## ")[0])
            check("found: 2 of 4 at the first pin, 1 of 3 at the second",
                  (got["sernau_found"], got["sernau_total"], got["community_found"], got["community_total"])
                  == (2, 4, 1, 3))
            d0 = row["here_it_is"]["sernau"]["declarations"][0]
            check("the statement is verbatim, from the keyword to its own `:=`",
                  d0["statement"] == "theorem here_it_is (n : Nat) (h : n = (let m := n; m)) :\n    n = n :="
                  and d0["lines"] == [3, 4])
            sys.path.insert(0, os.path.join(REPO, "tools"))
            import lean_statement as LS
            head = "lemma bars (a b : Int) :\n    0 ≤ a +\n      |a - b| + |b| := by"
            got_head = LS.find(head + "\n  sorry\n", "A.lean", "bars")
            check("a line that opens with an absolute value does not end the statement",
                  got_head["statement"] == head[:-len(" by")])
            arms = LS.find("def pick : Nat → Nat\n  | 0 => 1\n  | _ => 0\n", "A.lean", "pick")
            check("a definition by cases still stops before its first case",
                  arms["statement"] == "def pick : Nat → Nat")
            r = row["here_it_is"]["restatement"]
            check("the restatement is quoted whole, bare pipes and all, with a note",
                  r["text"] == "\\(|n|=n\\) holds." and any("|" in n for n in row["here_it_is"]["notes"]))
            check("a section 2 row is matched by the last part of its name",
                  row["enough"]["restatement"]["text"] == "Nat is inhabited.")
            check("a node with no restatement says so", row["moved_away"]["restatement"] is None
                  and "No restatement in sections 1 or 2" in md)
    print("%d of %d passed" % (sum(results), len(results)))
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
