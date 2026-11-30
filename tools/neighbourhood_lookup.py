#!/usr/bin/env python3
"""Which of a source name map's declarations does the top reach, and how far down?

    python -I tools/neighbourhood_lookup.py NAME_MAP.md NEEDED.json.gz INDEX OUT.md

Takes the tables of section 2's "Declarations with a match in the written name",
looks each declaration up in the export's index under its plain name and under
Lean's private spelling _private.<Module>.0.<name> (module from the file's
path), and reads its hops from a `path_find.py --json` needed list. Reads only.
"""
import gzip
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_read as IR  # noqa: E402

ROW = re.compile(r"^\| \[(\d+)\]\(\.\./rh-source/(src/[^#)]+\.lean)#L\d+\) \| ([^|]+?) \| `([^`]+)` \| ([^|]+?) \|\s*$")


def rows_of(text):
    section = text.split("### Declarations with a match in the written name", 1)[1]
    section = re.split(r"^## ", section, maxsplit=1, flags=re.M)[0]
    out, table_lines = [], 0
    for line in section.split("\n"):
        table_lines += line.startswith("| [")
        m = ROW.match(line)
        if m:
            no, path, kind, name, matched = m.groups()
            out.append({"line": int(no), "path": path, "kind": kind, "name": name,
                        "matched": matched.replace("`", "")})
    assert table_lines == len(out), "a table row was not understood"
    return out


def main(argv):
    name_map, needed_path, index, out_path = argv
    with open(name_map, "rb") as f:
        raw = f.read()
    rows = rows_of(raw.decode("utf-8").replace("\r\n", "\n"))
    with gzip.open(needed_path, "rb") as f:
        needed_raw = f.read()
    needed = json.loads(needed_raw.decode("utf-8"))
    top = "riemannHypothesis"
    hops = {x["name"]: x["hops"] for x in needed["needed"]}

    for r in rows:
        module = r["path"][len("src/"):-len(".lean")].replace("/", ".")
        r["private_name"] = "_private.%s.0.%s" % (module, r["name"])
    ix = IR.Index(index, check=False)
    ids = ix.find_names([r[k] for r in rows for k in ("name", "private_name")])
    wanted = set(ids.values())
    decl_of = {}
    for d in range(ix.counts["decl"]):
        for const in ix.decl_consts(d):
            if const[0] in wanted:
                decl_of[const[0]] = d

    for r in rows:
        found = [(spelling, ids[r[key]]) for spelling, key in (("plain", "name"), ("private", "private_name"))
                 if r[key] in ids and ids[r[key]] in decl_of]
        r["found"] = []
        for spelling, i in found:
            first = ix.name_full(ix.decl(decl_of[i])[1])     # a block is listed under its first type
            h = 0 if first == top else hops.get(first)
            r["found"].append((spelling, h))

    # for the ones not in the export: is the same last part there under another name?
    absent = [r for r in rows if not r["found"]]
    tails = {}
    for name in hops:
        tails.setdefault(name.rsplit(".", 1)[-1], []).append(name)
    for r in absent:
        r["same_last_part"] = len(tails.get(r["name"].rsplit(".", 1)[-1], []))

    reached = [r for r in rows if any(h is not None for _, h in r["found"])]
    unreached = [r for r in rows if r["found"] and r not in reached]
    both = sum(len(r["found"]) > 1 for r in rows)

    def best(r):
        return min(h for _, h in r["found"] if h is not None)

    out = ["# The Weil neighbourhood: which of these does `riemannHypothesis` reach?", "",
           "Made by `tools/neighbourhood_lookup.py`, reading only. The list is section 2 of "
           "`claims/name-map.md` (sha256 `%s...`): declarations in the source copy whose own name "
           "contains Weil, Frobenius, etale, cohomology, Deligne or Lefschetz. Reached and hops come "
           "from the needed list of `results/stage4-reductor-first.json.gz` (uncompressed sha256 `%s...`)."
           % (hashlib.sha256(raw).hexdigest()[:16], hashlib.sha256(needed_raw).hexdigest()[:16]), "",
           "**Hops** is the length of a shortest chain of uses up to `riemannHypothesis`. **Reached "
           "means the proof term's dependencies mention it. It does not say the declaration carries "
           "any weight in the argument, and a name containing a word says nothing about what the "
           "declaration proves.**", "",
           "## Counts", "", "| | |", "|---|---|",
           "| Declarations looked up | %d |" % len(rows),
           "| Reached | **%d** |" % len(reached),
           "| In the export but not reached | %d |" % len(unreached),
           "| Not found in the export under either spelling | **%d** |" % len(absent),
           "| Of the reached: found under the private spelling | %d |"
           % sum(any(s == "private" and h is not None for s, h in r["found"]) for r in reached),
           "| Found under both spellings | %d |" % both]
    if reached:
        hs = sorted(best(r) for r in reached)
        out.append("| Hops of the reached | %d to %d, median %d |" % (hs[0], hs[-1], hs[len(hs) // 2]))
    out += ["", "**Not found** does not mean not reached by another name: the source scan tracks "
            "namespaces from the text and can spell a name wrongly. The export holds only what its "
            "roots depend on, so a declaration that nothing uses is not in it at all. %d of the %d "
            "not found share their last name part with some reached declaration; they are **not** "
            "counted as reached." % (sum(r["same_last_part"] > 0 for r in absent), len(absent)), ""]

    terms = {}
    for r in rows:
        for t in {w.strip().lower() for w in r["matched"].split(",")}:
            c = terms.setdefault(t, [0, 0])
            c[0] += 1
            c[1] += r in reached
    out += ["## By matched word", "", "| Word | Declarations | Reached |", "|---|---|---|"]
    out += ["| %s | %d | %d |" % (t, a, b) for t, (a, b) in sorted(terms.items())]

    folders = {}
    for r in rows:
        key = "/".join(r["path"].split("/")[1:3])
        c = folders.setdefault(key, [0, 0])
        c[0] += 1
        c[1] += r in reached
    out += ["", "## By folder (two levels under `src/`)", "", "| Folder | Declarations | Reached |", "|---|---|---|"]
    out += ["| `%s` | %d | %d |" % (k, a, b) for k, (a, b) in sorted(folders.items())]

    out += ["", "## The full table", "", "In the order of the name map. Private spelling is marked.", "",
            "| Kind | Declaration | File and line | Reached | Hops |", "|---|---|---|---|---|"]
    for r in rows:
        if r in reached:
            private = any(s == "private" and h is not None for s, h in r["found"])
            state, h = "yes (private)" if private else "yes", str(best(r))
        else:
            state, h = "no" if r["found"] else "not in export", ""
        out.append("| %s | `%s` | %s:%d | %s | %s |" % (r["kind"], r["name"], r["path"], r["line"], state, h))
    with open(out_path, "wb") as f:
        f.write(("\n".join(out) + "\n").encode("utf-8"))
    print("%d looked up: %d reached, %d not reached, %d not found, %d both spellings"
          % (len(rows), len(reached), len(unreached), len(absent), both))
    ix.close()


if __name__ == "__main__":
    main(sys.argv[1:])
