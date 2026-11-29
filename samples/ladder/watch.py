"""Watch every move Lean makes on Ladder.lean.

Usage (in this folder, with Lean 4 on PATH; no Mathlib needed):

    python watch.py                 # check Ladder.lean, then capture every move
    python watch.py --lean PATH     # use a specific lean executable
    python watch.py --source-only   # no Lean: only what the source file says

What it does:
  1. Runs Lean on Ladder.lean as written. Any error stops the script.
  2. Writes Ladder_watch.lean: the same file with `trace_state` before every
     move, so Lean prints the goal it is looking at before each move. At the
     end it adds #print (the proof term the kernel checks), #print axioms, and a
     list of the constants each proof term uses.
  3. Runs Lean on Ladder_watch.lean and turns its messages into
     ladder-data.json, which the viewer page reads.

Nothing here is invented: every goal, term and axiom list comes from Lean's own
output. With --source-only those fields are left empty.
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "Ladder.lean")
WATCH = os.path.join(HERE, "Ladder_watch.lean")
OUT = os.path.join(HERE, "ladder-data.json")
NS = "Ladder"

MOVE_PREFIXES = ("rw ", "rw[", "rfl", "induction ")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def parse_source(text):
    """Split Ladder.lean into rungs, definitions and theorems with their moves."""
    lines = text.split("\n")
    rung = None
    items = []
    i = 0
    doc = None
    doc_start = None
    while i < len(lines):
        line = lines[i]
        m = re.match(r"/-! ## (Rung \d+): (.*?) -/", line.strip())
        if m:
            rung = {"id": m.group(1), "title": m.group(2)}
            i += 1
            continue
        if line.startswith("/--"):
            doc_start = i
            buf = [line]
            while not buf[-1].rstrip().endswith("-/"):
                i += 1
                buf.append(lines[i])
            d = "\n".join(buf)
            d = d[3:-2].strip()
            doc = re.sub(r"\s+", " ", d)
            i += 1
            continue
        m = re.match(r"(theorem|noncomputable def|inductive) (\w+)", line)
        if m:
            kind = {"theorem": "theorem", "noncomputable def": "def", "inductive": "inductive"}[m.group(1)]
            name = m.group(2)
            start = i
            j = i
            while j + 1 < len(lines) and lines[j + 1].strip() != "":
                j += 1
            block = lines[start:j + 1]
            item = {
                "kind": kind,
                "name": name,
                "full_name": f"{NS}.{name}",
                "rung": rung["id"] if rung else None,
                "doc": doc,
                "line": start + 1,
                "source": "\n".join(block),
            }
            if kind == "theorem":
                header = " ".join(l.strip() for l in block)
                hm = re.match(r"theorem \w+ (.*?) := by", header)
                item["statement_src"] = hm.group(1) if hm else None
                moves = []
                case = None
                for k in range(start, j + 1):
                    s = lines[k].strip()
                    cm = re.match(r"\| (\w+)", s)
                    if cm:
                        case = cm.group(1)
                        continue
                    if s.startswith(MOVE_PREFIXES):
                        moves.append({"line": k + 1, "indent": len(lines[k]) - len(lines[k].lstrip()),
                                      "case": case if len(lines[k]) - len(lines[k].lstrip()) > 2 else None,
                                      "move": s})
                item["moves"] = moves
            items.append(item)
            doc = None
            i = j + 1
            continue
        if line.strip() and not line.startswith("--"):
            doc = None if not line.startswith("/--") else doc
        i += 1
    rungs = []
    for it in items:
        if it["rung"] and (not rungs or rungs[-1]["id"] != it["rung"]):
            title = re.search(r"/-! ## " + it["rung"] + r": (.*?) -/", text).group(1)
            rungs.append({"id": it["rung"], "title": title, "names": []})
        if rungs and it["rung"] == rungs[-1]["id"]:
            rungs[-1]["names"].append(it["name"])
    return items, rungs


def uses_in_source(items):
    """Which earlier facts each proof names in its moves (from the source text)."""
    names = [it["name"] for it in items if it["kind"] in ("theorem", "def")]
    out = {}
    for it in items:
        if it["kind"] != "theorem":
            continue
        used = []
        for mv in it["moves"]:
            for n in names:
                if n != it["name"] and re.search(r"(?<![\w.])" + re.escape(n) + r"(?![\w])", mv["move"]):
                    if n not in used:
                        used.append(n)
        out[it["name"]] = used
    return out


def make_watch_file(text, items):
    """Insert `trace_state` before each move; add #print, axioms and used constants."""
    lines = text.split("\n")
    move_lines = {}
    for it in items:
        if it["kind"] == "theorem":
            for idx, mv in enumerate(it["moves"]):
                move_lines[mv["line"]] = (it["name"], idx)
    # The watch section below needs Lean's own library (it ships with the
    # toolchain). Only the watch copy imports it; Ladder.lean is untouched.
    out = ["import Lean"]
    mapping = {}  # watch line number (1-based) -> (theorem, move index)
    end_idx = max(i for i, l in enumerate(lines) if l.strip() == f"end {NS}")
    for i, line in enumerate(lines):
        n = i + 1
        if i == end_idx:
            break
        if n in move_lines:
            indent = len(line) - len(line.lstrip())
            out.append(" " * indent + "trace_state")
            mapping[len(out)] = move_lines[n]
        out.append(line)
    tail_start = len(out) + 1
    thms = [it for it in items if it["kind"] == "theorem"]
    everything = [it for it in items if it["kind"] in ("theorem", "def")]
    out.append("")
    out.append("/-! ## Watch section (added by watch.py) -/")
    for it in everything:
        out.append(f"set_option pp.proofs true in")
        out.append(f"#print {it['full_name']}")
    for it in thms:
        out.append(f"#print axioms {it['full_name']}")
    out.append("open Lean in")
    out.append("#eval show Elab.Command.CommandElabM Unit from do")
    out.append("  let env ← getEnv")
    names = ", ".join("`" + it["full_name"] for it in everything)
    out.append(f"  for n in [{names}] do")
    out.append("    match env.find? n with")
    out.append("    | some ci =>")
    out.append("      let used := ((ci.value? (allowOpaque := true)).map (·.getUsedConstants)).getD #[]")
    out.append('      logInfo m!"USES {n} :: {used.toList}"')
    out.append("    | none => logInfo m!\"MISSING {n}\"")
    out.append("")
    out.append(f"end {NS}")
    out.append("")
    return "\n".join(out), mapping, tail_start


def run_lean(lean, path):
    """Run Lean with --json; return a list of messages {line, col, severity, text}."""
    proc = subprocess.run([lean, "--json", os.path.basename(path)], cwd=HERE,
                          capture_output=True, encoding="utf-8", errors="replace")
    msgs = []
    raw = []
    for ln in proc.stdout.splitlines():
        ln = ln.strip()
        if not ln:
            continue
        try:
            m = json.loads(ln)
        except ValueError:
            raw.append(ln)
            continue
        pos = m.get("pos") or {}
        msgs.append({
            "line": pos.get("line"),
            "col": pos.get("column"),
            "severity": m.get("severity"),
            "text": m.get("data") if isinstance(m.get("data"), str) else json.dumps(m.get("data")),
        })
    if not msgs and (raw or proc.stderr.strip()):
        # Not JSON: fall back to Lean's plain "file:line:col: severity: text" format.
        cur = None
        for ln in (proc.stdout + "\n" + proc.stderr).splitlines():
            m = re.match(r".*?:(\d+):(\d+): (error|warning|info|information): ?(.*)", ln)
            if m:
                cur = {"line": int(m.group(1)), "col": int(m.group(2)),
                       "severity": {"info": "information"}.get(m.group(3), m.group(3)), "text": m.group(4)}
                msgs.append(cur)
            elif cur is not None:
                cur["text"] += "\n" + ln
    return proc.returncode, msgs, proc.stderr


def lean_version(lean):
    try:
        return subprocess.run([lean, "--version"], capture_output=True, encoding="utf-8").stdout.strip()
    except OSError:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lean", default="lean")
    ap.add_argument("--source-only", action="store_true")
    args = ap.parse_args()

    text = read(SRC)
    items, rungs = parse_source(text)
    src_uses = uses_in_source(items)
    thms = [it for it in items if it["kind"] == "theorem"]
    data = {
        "format": "lean-ladder/1",
        "source_file": "Ladder.lean",
        "source_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        "lean_version": None,
        "captured_by_lean": False,
        "rungs": rungs,
        "items": items,
    }
    for t in thms:
        t["uses_source"] = src_uses[t["name"]]
        t["goals_before"] = [None] * len(t["moves"])
        t["kernel_term"] = None
        t["axioms"] = None
        t["uses_kernel"] = None

    if not args.source_only:
        ver = lean_version(args.lean)
        if not ver:
            sys.exit(f"Could not run '{args.lean}'. Put Lean 4 on PATH or pass --lean.")
        data["lean_version"] = ver
        print("Lean:", ver)

        code, msgs, err = run_lean(args.lean, SRC)
        errors = [m for m in msgs if m["severity"] == "error"]
        if errors or code != 0:
            for m in errors:
                print(f"ERROR line {m['line']}: {m['text']}")
            if err.strip():
                print(err.strip()[:2000])
            sys.exit("Ladder.lean did not check cleanly. Fix it first (keep every statement the same).")
        print(f"Ladder.lean checks cleanly ({len(msgs)} messages, 0 errors).")

        wtext, mapping, tail_start = make_watch_file(text, items)
        with open(WATCH, "w", encoding="utf-8", newline="\n") as f:
            f.write(wtext)
        code, msgs, err = run_lean(args.lean, WATCH)
        errors = [m for m in msgs if m["severity"] == "error"]
        if errors:
            for m in errors[:20]:
                print(f"ERROR in watch file line {m['line']}: {m['text']}")
            sys.exit("Ladder_watch.lean had errors; nothing written.")

        by_name = {t["name"]: t for t in thms}
        full_to_short = {it["full_name"]: it["name"] for it in items}
        traced = 0
        for m in msgs:
            if m["line"] in mapping and m["severity"] == "information":
                name, idx = mapping[m["line"]]
                by_name[name]["goals_before"][idx] = m["text"]
                traced += 1
        # Tail messages: #print terms, axioms, used constants.
        prints = [m for m in msgs if m["line"] and m["line"] >= tail_start]
        for m in prints:
            t = m["text"] or ""
            am = re.match(r"'(.+?)' (does not depend on any axioms|depends on axioms: \[(.*)\])", t)
            if am:
                short = full_to_short.get(am.group(1))
                if short in by_name:
                    by_name[short]["axioms"] = [] if am.group(3) is None else [a.strip() for a in am.group(3).split(",")]
                continue
            um = re.match(r"USES (\S+) :: \[(.*)\]", t, re.S)
            if um:
                short = full_to_short.get(um.group(1))
                used = [u.strip() for u in um.group(2).replace("\n", " ").split(",") if u.strip()]
                for it in items:
                    if it["name"] == short:
                        it["uses_kernel"] = used
                continue
            for it in items:
                if it["kind"] in ("theorem", "def") and re.match(r"(@\[.*?\]\s*)?(noncomputable )?(theorem|def) " + re.escape(it["full_name"]) + r"\b", t):
                    it["kernel_term"] = t
        missing = sum(1 for t in thms for g in t["goals_before"] if g is None)
        data["captured_by_lean"] = True
        print(f"Moves traced: {traced} (missing {missing}).")
        print(f"Proof terms captured: {sum(1 for t in thms if t['kernel_term'])} of {len(thms)}.")
        print(f"Axiom lists captured: {sum(1 for t in thms if t['axioms'] is not None)} of {len(thms)}.")

    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(f"Wrote {os.path.basename(OUT)}: {len(thms)} theorems, "
          f"{sum(len(t['moves']) for t in thms)} moves.")

    template = os.path.join(HERE, "viewer_template.html")
    if os.path.exists(template):
        page = read(template)
        blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
        marker = "/*LADDER_DATA*/null"
        if marker in page:
            page = page.replace(marker, blob)
            with open(os.path.join(HERE, "ladder-viewer.html"), "w", encoding="utf-8", newline="\n") as f:
                f.write(page)
            print("Wrote ladder-viewer.html (open it in a browser).")


if __name__ == "__main__":
    main()
