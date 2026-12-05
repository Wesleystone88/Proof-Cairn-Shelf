#!/usr/bin/env python3
"""Place the Lean anchors of Askianakis's operation ledger on our map of the proof.

    python -I tools/askianakis_crosswalk.py --pdf PDF --pages 19-21 --ledger CSV --archive lean.tar.gz
        --listing GIT_LSTREE --extract NEWDIR --index INDEX --tree SPINE_TREE.md --out OUT.json --md OUT.md
        [--sample CSV]...

Written 4 December 2026 by Claude Code, JOB 132 of prompts/CC-13-now.md. Descriptive.

1. LINKS. The paper's link annotations are read with this file's own small PDF reader. A row of the
   appendix is a link to a line of the ledger (`operations.csv?plain=1#L<n>`); the Lean links whose
   rectangle's middle lies in that row's height are that operation's. The ledger record on physical line n
   gives the operation's ID.
2. ANCHORS. A link into leanprover-community/riemann-hypothesis at commit 40e56bab, `/src/PATH#L<n>`, is a
   file-and-line anchor. Anything else is recorded and left alone.
3. SOURCE. Only the files named by anchors are taken out of the source archive, into NEWDIR, and each is
   checked against that commit's blob id in LISTING (`git ls-tree -r -z`).
4. NAMES. `declaration_at` finds the declaration the line starts or falls in (its doc comment, attributes
   and `... in` prefixes included) and builds the full name from the `namespace` blocks, `_root_` and
   `private`. It is a reader of this proof's layout, not a Lean parser: it takes commands to start at the
   left margin. A line it cannot place is reported with the reason, never guessed.
5. MAP. The name is looked up in the index by its exact parts. Cone, region, depth, immediate dominator
   and trunk are read from the saved spine tree of riemannHypothesis, which knows declarations by printed
   name only: if a node prints a name that two declarations of the index share, nothing is placed. TRUNK: from the top, follow the child
   with the largest region while it holds at least half of its parent's (tools/spine_below.py's rule).

Standard library only.
"""
import argparse
import csv
import gzip
import hashlib
import io
import json
import os
import re
import sys
import tarfile
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

COMMIT = "40e56bab026552e089d7afcfeff08d2defb9c005"
ANCHOR = re.compile(r"https://github\.com/leanprover-community/riemann-hypothesis/blob/%s/(src/[^#?]+\.lean)#L([0-9]+)"
                    % COMMIT)
ROW_LINK = re.compile(r"/data/operations\.csv\?plain=1#L([0-9]+)\Z")

# ---------------------------------------------------------------- a PDF's links
OBJ = re.compile(rb"(?m)^(\d+) (\d+) obj\b")


def pdf_objects(data):
    """{object number: (dictionary bytes, stream bytes or None)}, object streams opened."""
    objs, pos = {}, 0
    while True:
        m = OBJ.search(data, pos)
        if not m:
            break
        n, i = int(m.group(1)), m.end()
        end, s = data.find(b"endobj", i), data.find(b"stream", i)
        if s != -1 and s < end:
            head = data[i:s]
            length = re.search(rb"/Length (\d+)(?!\d)(?! \d+ R)", head)
            if not length:
                raise SystemExit("object %d: a stream whose length is not written in its dictionary" % n)
            j = s + 6
            j += 2 if data[j:j + 2] == b"\r\n" else 1
            stream = data[j:j + int(length.group(1))]
            end = data.find(b"endobj", j + len(stream))
            objs[n] = (head, stream)
        else:
            objs[n] = (data[i:end], None)
        pos = end + 6
    for head, stream in list(objs.values()):
        if stream is None or not re.search(rb"/Type\s*/ObjStm", head):
            continue
        text = zlib.decompress(stream) if b"/FlateDecode" in head else stream
        count = int(re.search(rb"/N (\d+)", head).group(1))
        first = int(re.search(rb"/First (\d+)", head).group(1))
        table = [int(x) for x in text[:first].split()]
        for k in range(count):
            a = first + table[2 * k + 1]
            z = first + table[2 * k + 3] if k + 1 < count else len(text)
            objs[table[2 * k]] = (text[a:z], None)
    return objs


def pdf_string(d, at):
    """the literal string that opens at d[at] == '(' """
    out, depth, i = bytearray(), 0, at
    escapes = {ord("n"): 10, ord("r"): 13, ord("t"): 9, ord("b"): 8, ord("f"): 12}
    while True:
        c = d[i]
        if c == 92:
            nxt = d[i + 1]
            if 48 <= nxt <= 55:
                digits = re.match(rb"[0-7]{1,3}", d[i + 1:i + 4]).group(0)
                out.append(int(digits, 8) & 255)
                i += 1 + len(digits)
                continue
            if nxt not in (10, 13):
                out.append(escapes.get(nxt, nxt))
            i += 2
            continue
        if c == 40:
            depth += 1
            if depth == 1:
                i += 1
                continue
        elif c == 41:
            depth -= 1
            if depth == 0:
                return bytes(out)
        out.append(c)
        i += 1


def pdf_links(data):
    """per page, in order: [{"uri", "rect"}] of its URI link annotations"""
    objs = pdf_objects(data)
    cats = [d for d, _ in objs.values() if re.search(rb"/Type\s*/Catalog", d)]
    if len(cats) != 1:
        raise SystemExit("%d catalogs in the PDF" % len(cats))
    pages = []

    def walk(n):
        d = objs[n][0]
        if re.search(rb"/Type\s*/Pages\b", d):
            for k in re.findall(rb"(\d+) 0 R", re.search(rb"/Kids\s*\[(.*?)\]", d, re.S).group(1)):
                walk(int(k))
        else:
            pages.append(d)

    walk(int(re.search(rb"/Pages (\d+) 0 R", cats[0]).group(1)))
    out = []
    for d in pages:
        links = []
        m = re.search(rb"/Annots\s*(\[[^\]]*\]|\d+ 0 R)", d)
        if m:
            a = m.group(1)
            if not a.startswith(b"["):
                a = objs[int(a.split()[0])][0]
            for ref in re.findall(rb"(\d+) 0 R", a):
                x = objs[int(ref)][0]
                act = re.search(rb"/A (\d+) 0 R", x)
                body = x + (objs[int(act.group(1))][0] if act else b"")
                u = re.search(rb"/URI\s*\(", body)
                r = re.search(rb"/Rect\s*\[([^\]]*)\]", x)
                if u and r:
                    links.append({"uri": pdf_string(body, u.end() - 1).decode("utf-8"),
                                  "rect": [float(v) for v in r.group(1).split()]})
        out.append(links)
    return out


def appendix_rows(pages, first, last):
    """[{page, ledger_line, lean_links}] for the rows on pages first..last, and the Lean links in no row"""
    rows, loose = [], []
    for pno in range(first, last + 1):
        links = pages[pno - 1]
        here = []
        for a in links:
            m = ROW_LINK.search(a["uri"])
            if m:
                here.append({"page": pno, "ledger_line": int(m.group(1)), "lo": min(a["rect"][1], a["rect"][3]),
                             "hi": max(a["rect"][1], a["rect"][3]), "lean_links": []})
        for a in links:
            if "/leanprover-community/riemann-hypothesis/" not in a["uri"]:
                continue
            mid = (a["rect"][1] + a["rect"][3]) / 2
            inside = [r for r in here if r["lo"] <= mid <= r["hi"]]
            if len(inside) == 1:
                if a["uri"] not in inside[0]["lean_links"]:
                    inside[0]["lean_links"].append(a["uri"])
            else:
                loose.append({"page": pno, "uri": a["uri"], "rows": len(inside)})
        rows += sorted(here, key=lambda r: -r["hi"])
    for r in rows:
        del r["lo"], r["hi"]
    return rows, loose


# ---------------------------------------------------------------- a Lean file's names
def blank_comments(text):
    """(the text with comments and string contents blanked, line breaks kept; the lines a doc comment covers)"""
    out, docs, i, n, line = [], [], 0, len(text), 1
    while i < n:
        two = text[i:i + 2]
        if two == "--":
            j = text.find("\n", i)
            j = n if j < 0 else j
            out.append(" " * (j - i))
            i = j
        elif two == "/-":
            depth, j = 1, i + 2
            while j < n and depth:
                if text[j:j + 2] == "/-":
                    depth, j = depth + 1, j + 2
                elif text[j:j + 2] == "-/":
                    depth, j = depth - 1, j + 2
                else:
                    j += 1
            chunk = text[i:j]
            if text[i:i + 3] == "/--":
                docs.append((line, line + chunk.count("\n")))
            out.append("".join(c if c == "\n" else " " for c in chunk))
            line += chunk.count("\n")
            i = j
        elif text[i] == '"':
            j = i + 1
            while j < n and text[j] != '"':
                j += 2 if text[j] == "\\" else 1
            chunk = text[i + 1:j]
            out.append('"' + "".join(c if c == "\n" else " " for c in chunk) + '"')
            line += chunk.count("\n")
            i = j + 1
        elif text[i] == "'" and re.match(r"'(\\.|[^\\'\n])'", text[i:i + 4]) and (i == 0 or not (
                text[i - 1].isalnum() or text[i - 1] in "_'")):
            m = re.match(r"'(\\.|[^\\'\n])'", text[i:i + 4])
            out.append(" " * len(m.group(0)))
            i += len(m.group(0))
        else:
            if text[i] == "\n":
                line += 1
            out.append(text[i])
            i += 1
    return "".join(out), docs


MODIFIERS = ("private", "protected", "public", "noncomputable", "unsafe", "partial", "nonrec", "scoped", "local")
DECLS = ("theorem", "lemma", "def", "abbrev", "instance", "structure", "class", "inductive", "opaque", "axiom",
         "example")
OTHERS = ("namespace", "section", "end", "open", "universe", "universes", "variable", "set_option", "import",
          "mutual", "attribute", "include", "omit", "notation", "macro", "macro_rules", "syntax", "elab",
          "declare_syntax_cat", "deriving", "initialize", "alias", "irreducible_def", "infix", "infixl", "infixr",
          "prefix", "postfix", "export", "module", "assert_not_exists", "register_simp_attr", "run_cmd")
PART = r"(?:«[^»]*»|(?![0-9])[^\s.(){}\[\]:«»⦃⦄,;|@#\"⟨⟩]+)"
NAME = re.compile(r"%s(?:\.%s)*" % (PART, PART))


def parts_of(name):
    return [p[1:-1] if p.startswith("«") else p for p in re.findall(PART, name)]


def skip_attributes(s, i):
    """past any `@[...]` groups (brackets counted) starting at s[i:]"""
    while True:
        m = re.compile(r"\s*@\[").match(s, i)
        if not m:
            return i
        depth, j = 1, m.end()
        while j < len(s) and depth:
            depth += {"[": 1, "]": -1}.get(s[j], 0)
            j += 1
        i = j


def commands(clean):
    """every command that starts at the left margin: {line, kind, word, modifiers, rest}"""
    starts = [0] + [m.end() for m in re.finditer("\n", clean)]
    found, pending, done = [], None, -1
    word_re = re.compile(r"\s*(#?[A-Za-z_]+)")
    for number, at in enumerate(starts, 1):
        if at >= len(clean) or clean[at] in " \t\n\r" or at <= done:
            continue                              # (`done`: a word already read from an earlier line)
        i = skip_attributes(clean, at)
        modifiers = []
        while True:
            m = word_re.match(clean, i)
            if m and m.group(1) in MODIFIERS:
                modifiers.append(m.group(1))
                i = skip_attributes(clean, m.end())
                continue
            break
        word = m.group(1) if m else ""
        if m:
            done = m.start(1)
        if word in DECLS:
            kind = "declaration"
        elif word in OTHERS or word.startswith("#"):
            kind = "other"
        elif at != i or clean.startswith("@[", at) or modifiers:
            kind = "prefix"                       # attributes or modifiers alone on their line
        else:
            continue                              # a continuation written at the margin (`| ...`, `where`)
        eol = clean.find("\n", m.end() if m else i)
        cmd = {"line": number, "kind": kind, "word": word, "modifiers": modifiers,
               "after": m.end() if m else i, "end_of_line": len(clean) if eol < 0 else eol}
        if kind == "other" and word in ("open", "set_option", "variable", "universe", "omit", "include", "attribute"):
            text = clean[cmd["after"]:cmd["end_of_line"]]
            if re.search(r"(?:^|\s)in\s*$", text):
                cmd["kind"] = "prefix"
        if cmd["kind"] == "prefix":
            pending = pending or {"line": number, "modifiers": []}
            pending["modifiers"] += modifiers
            continue
        if pending and cmd["kind"] == "declaration":
            cmd["prefix_line"] = pending["line"]
            cmd["modifiers"] = pending["modifiers"] + modifiers
        pending = None
        found.append(cmd)
    return found


def declaration_at(text, line, path):
    """The declaration that `line` starts or falls in. path is relative to the source root, e.g.
    Development/X/File.lean. Returns {"parts", "private", "kind", "first_line", "last_line"} or {"reason"}."""
    clean, docs = blank_comments(text)
    lines = clean.split("\n")
    if not 1 <= line <= len(lines):
        return {"reason": "line %d is outside the file (%d lines)" % (line, len(lines))}
    cmds = commands(clean)
    for c in cmds:
        c.setdefault("prefix_line", c["line"])
        for a, b in reversed(docs):              # doc comments directly above belong to the command
            if b < c["prefix_line"] and not any(x.strip() for x in lines[b:c["prefix_line"] - 1]):
                c["prefix_line"] = a
    scope = []                                   # (kind, name part or None)
    for k, c in enumerate(cmds):
        stop = cmds[k + 1]["prefix_line"] - 1 if k + 1 < len(cmds) else len(lines)
        last = stop
        while last > c["line"] and not lines[last - 1].strip():
            last -= 1
        rest = clean[c["after"]:c["end_of_line"]]
        if c["prefix_line"] <= line <= max(last, c["line"]):
            if c["kind"] != "declaration":
                return {"reason": "the line is in a `%s` command, not a declaration" % c["word"]}
            return name_of(clean, c, scope, path, last)
        if c["prefix_line"] > line:
            break
        if c["word"] == "namespace":
            m = NAME.search(rest)
            scope += [("namespace", p) for p in parts_of(m.group(0))]
        elif c["word"] == "section":
            m = NAME.search(rest)
            scope += [("section", p) for p in parts_of(m.group(0))] if m else [("section", None)]
        elif c["word"] == "mutual":
            scope.append(("mutual", None))
        elif c["word"] == "end":
            m = NAME.search(rest)
            closing = parts_of(m.group(0)) if m else [None]
            if len(closing) > len(scope):
                return {"reason": "an `end` on line %d closes more than is open" % c["line"]}
            tail = scope[-len(closing):]
            if m and [p for _, p in tail] != closing:
                return {"reason": "the `end` on line %d does not match what is open" % c["line"]}
            del scope[-len(closing):]
    return {"reason": "the line is in no declaration"}


def name_of(clean, c, scope, path, last):
    i = c["after"]
    word = c["word"]
    if word == "example":
        return {"reason": "an `example` has no name"}
    if word == "class":
        m = re.compile(r"\s+(inductive|abbrev)\b").match(clean, i)
        if m:
            i = m.end()
    if word == "instance":
        m = re.compile(r"\s*\(\s*priority\s*:=[^)]*\)").match(clean, i)
        if m:
            i = m.end()
    m = re.compile(r"\s*(%s)" % NAME.pattern).match(clean, i)
    if not m:
        return {"reason": "an `instance` with no written name: Lean makes one up" if word == "instance"
                else "no name follows `%s`" % word}
    own = parts_of(m.group(1))
    if own[0] == "_root_":
        full = own[1:]
    else:
        full = [p for kind, p in scope if kind == "namespace"] + own
    private = "private" in c["modifiers"]
    if private:
        module = path[:-len(".lean")].split("/")
        full = ["_private"] + module + [0] + full
    return {"parts": full, "private": private, "kind": word, "first_line": c["prefix_line"], "last_line": last}


# ---------------------------------------------------------------- names in an index
def name_parts(ix, n):
    out = []
    while n:
        kind, pre, num = ix.name(n)
        out.append(ix.name_part(n).decode("utf-8") if kind == 1 else num)
        n = pre
    return out[::-1]


def spell(parts):
    return ".".join(str(p) for p in parts)


def printing_as(ix, g, wanted):
    """{printed name: [name ids of the constants that print that way]}, in one pass"""
    by_tail = {}
    for w in wanted:
        by_tail.setdefault(w.rsplit(".", 1)[-1].encode("utf-8"), set()).add(w)
    found = {w: [] for w in wanted}
    for n in g.decl_of:
        part = ix.name_part(n)
        for tail, group in by_tail.items() if not part or b"." in part else ((part, by_tail.get(part, ())),):
            full = ix.name_full(n) if group else None
            if full in group and n not in found[full]:
                found[full].append(n)
    return found


# ---------------------------------------------------------------- the run
def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def extract(archive, listing, wanted, folder):
    """{path under lean/: text} for the wanted files, written under folder, each checked against the listing"""
    blobs = {}
    with open(listing, "rb") as f:
        for rec in f.read()[:-1].split(b"\0"):
            head, _, name = rec.partition(b"\t")
            blobs[name.decode("utf-8", "surrogateescape")] = head.split()[2].decode()
    for p in wanted:
        if not re.fullmatch(r"src/(?:[^/\\:]+/)*[^/\\:]+\.lean", p) or "/../" in "/" + p or "/./" in "/" + p:
            raise SystemExit("refused: not a plain path under src/: %r" % p)
    os.makedirs(folder)
    out = {}
    with gzip.open(archive, "rb") as raw, tarfile.open(fileobj=raw, mode="r|", encoding="utf-8",
                                                       errors="surrogateescape") as tar:
        for m in tar:
            p = m.name[len("lean/"):] if m.name.startswith("lean/") else None
            if p in wanted and m.isreg():
                data = tar.extractfile(m).read()
                if hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() != blobs.get(p):
                    raise SystemExit("%s in the archive is not the commit's blob" % p)
                target = os.path.join(folder, "lean", *p.split("/"))
                os.makedirs(os.path.dirname(target), exist_ok=True)
                with open(target, "xb") as f:
                    f.write(data)
                out[p] = data.decode("utf-8")
            tar.members = []
    return out


def place(index, tree_path, found):
    """for each wanted name (a tuple of parts): where it sits, or why not"""
    import index_read as IR
    import spine as SP
    import spine_below as SB
    ix = IR.Index(index, check=False)
    g = SP.IndexGraph(ix)
    spelled = printing_as(ix, g, sorted({spell(p) for p in found}))
    names, sizes, parents, tree_sha = SB.read_tree(tree_path)
    SB.check_tree(sizes, parents)
    trunk, at = [0], 0
    children = {}
    for i in range(1, len(names)):
        children.setdefault(parents[i], []).append(i)
    while children.get(at):
        big = max(children[at], key=lambda i: sizes[i])
        if 2 * sizes[big] < sizes[at]:
            break
        trunk.append(big)
        at = big
    by_name = {}
    for i, n in enumerate(names):
        by_name.setdefault(n, []).append(i)
    out = {}
    exact = {p: [n for n in spelled[spell(p)] if name_parts(ix, n) == list(p)] for p in found}
    # the tree knows its declarations only by their printed primary names: which of those names do two
    # declarations of the index share?
    primaries = {ix.name_full(ix.decl(g.decl_of[h[0]])[1]) for h in exact.values() if len(h) == 1}
    printed = printing_as(ix, g, sorted(primaries))
    alike = {w: len({g.decl_of[n] for n in ids if ix.decl(g.decl_of[n])[1] == n}) for w, ids in printed.items()}
    for p in found:
        hits = exact[p]
        if len(hits) != 1:
            out[p] = {"in_index": False, "reason": "no constant of the index has exactly these parts"}
            continue
        d = g.decl_of[hits[0]]
        primary = ix.name_full(ix.decl(d)[1])
        row = {"in_index": True, "decl": d, "declaration": primary, "kind": IR.DECL_KINDS[ix.decl(d)[0]]}
        nodes = by_name.get(primary, [])
        if not nodes:
            row.update(in_cone=False)
        elif len(nodes) > 1 or alike[primary] != 1:
            row["map"] = ("%d declarations of the index and %d nodes of the tree print as this name: not placed"
                          % (alike[primary], len(nodes)))
        else:
            i = nodes[0]
            depth, j = 0, i
            while parents[j] is not None:
                depth, j = depth + 1, parents[j]
            row.update(in_cone=True, region=sizes[i], depth=depth,
                       immediate_dominator=None if parents[i] is None else names[parents[i]], on_trunk=i in trunk)
        out[p] = row
    return out, {"index_fingerprint": ix.fingerprint, "export_sha256": ix.source["sha256"], "tree_sha256": tree_sha,
                 "trunk": [names[i] for i in trunk], "tree_nodes": len(names)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for opt in ("pdf", "pages", "ledger", "archive", "listing", "extract", "index", "tree", "out", "md"):
        ap.add_argument("--" + opt, required=True)
    ap.add_argument("--sample", action="append", default=[])
    a = ap.parse_args(argv)
    taken = [p for p in (a.out, a.md, a.extract) if os.path.lexists(p)]
    if taken:
        sys.exit("refused: already there: %s" % ", ".join(taken))
    with open(a.ledger, "rb") as f:
        ledger_bytes = f.read()
    text = ledger_bytes.decode("utf-8")
    ledger = list(csv.DictReader(io.StringIO(text, newline="")))
    physical = text.split("\n")
    if len(physical) - 2 != len(ledger):
        sys.exit("the ledger has records over several lines: a line number would not name a record")
    by_line = {n: ledger[n - 2] for n in range(2, len(ledger) + 2)}

    with open(a.pdf, "rb") as f:
        pages = pdf_links(f.read())
    first, last = (int(x) for x in a.pages.split("-"))
    rows, loose = appendix_rows(pages, first, last)
    joined = []
    for r in rows:
        rec = by_line.get(r["ledger_line"])
        if rec is None:
            sys.exit("the paper links ledger line %d, which holds no record" % r["ledger_line"])
        joined.append({"id": rec["id"], "page": r["page"], "ledger_line": r["ledger_line"],
                       "paper_links": r["lean_links"], "ledger_producer": rec["producer_source"],
                       "agrees": r["lean_links"] == [rec["producer_source"]]})
    ids = [j["id"] for j in joined]
    inventory = [r["id"] for r in ledger if r["route"] in ("original", "original pilot") and r["id"][0] in "AG"]
    links = {"rows_on_pages": len(joined), "distinct_ids": len(set(ids)),
             "ids_equal_the_ledgers_A_and_G_rows": sorted(ids) == sorted(inventory),
             "producers_agreeing": sum(j["agrees"] for j in joined), "lean_links_in_no_row": loose,
             "rows": joined}

    anchors, other = {}, []
    for r in ledger:
        for column in ("producer_source", "consumer_source"):
            m = ANCHOR.fullmatch(r[column])
            if m:
                anchors[(r["id"], column)] = (m.group(1), int(m.group(2)))
            else:
                other.append({"id": r["id"], "column": column, "value": r[column],
                              "reason": "a link into another repository" if r[column].startswith("https://")
                              else "not a file-and-line anchor"})
    wanted = {p for p, _ in anchors.values()}
    sources = extract(a.archive, a.listing, wanted, a.extract)
    named = {}
    for key, (path, line) in anchors.items():
        if path not in sources:
            named[key] = {"reason": "the archive holds no regular file at this path"}
        else:
            named[key] = declaration_at(sources[path], line, path[len("src/"):])
    indented = sum(len(re.findall(r"(?m)^[ \t]+(?:private |protected |noncomputable )*(?:theorem|lemma|def|abbrev|"
                                  r"structure|inductive|namespace) ", blank_comments(t)[0])) for t in sources.values())
    places, facts = place(a.index, a.tree, sorted({tuple(v["parts"]) for v in named.values() if "parts" in v},
                                                  key=repr))
    anchor_rows = []
    for r in ledger:
        for column in ("producer_source", "consumer_source"):
            key = (r["id"], column)
            if key not in anchors:
                continue
            path, line = anchors[key]
            row = {"id": r["id"], "route": r["route"], "operation": r["name"], "column": column[:-len("_source")],
                   "path": path, "line": line}
            v = named[key]
            if "parts" not in v:
                row.update(resolved=False, reason=v["reason"])
            else:
                where = places[tuple(v["parts"])]
                row.update(resolved=where["in_index"], name_parts=v["parts"], source_kind=v["kind"],
                           private=v["private"], source_lines=[v["first_line"], v["last_line"]],
                           name_on_the_line=str(v["parts"][-1]) in sources[path].split("\n")[line - 1], **where)
            anchor_rows.append(row)

    samples = []
    for path in a.sample:
        with open(path, "rb") as f:
            data = f.read()
        lines = data.split(b"\n")
        recs = list(csv.DictReader(io.StringIO(data.decode("utf-8"), newline="")))
        own = ledger_bytes.split(b"\n")
        samples.append({"file": os.path.basename(path), "sha256": hashlib.sha256(data).hexdigest(),
                        "same_columns_as_the_ledger": lines[0] == own[0],
                        "rows": [{"id": s["id"],
                                  "whole_record_identical_to_the_ledger": any(x in own for x in lines[1:]
                                                                             if x.startswith(s["id"].encode() + b",")),
                                  "shared_columns_differing": sorted(
                                      c for r in ledger if r["id"] == s["id"] for c in r if s.get(c) != r[c]),
                                  "as_given": {c: s[c] for c in s if c not in ledger[0]}} for s in recs]})

    ag = [r for r in ledger if r["id"] in set(inventory)]
    res = {"descriptive": True,
           "pdf_sha256": sha256_of(a.pdf), "ledger_sha256": hashlib.sha256(ledger_bytes).hexdigest(),
           "ledger_records": len(ledger), "commit": COMMIT, "archive_sha256": sha256_of(a.archive),
           "inventory_rows": len(inventory),
           "inventory_distinct_pairs": len({(r["producer_source"], r["consumer_source"]) for r in ag}),
           "links": links, "files_extracted": len(sources), "indented_declaration_lines_in_them": indented,
           "anchors": anchor_rows, "not_anchors": other, "samples": samples}
    res.update(facts)
    with open(a.out, "x", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
        f.write("\n")
    with open(a.md, "x", encoding="utf-8", newline="\n") as f:
        f.write(report(res))
    got = [r for r in anchor_rows if r["resolved"]]
    print("rows %d, producers agreeing %d, loose links %d" % (len(joined), links["producers_agreeing"], len(loose)))
    print("anchors %d, resolved %d, in cone %d; files %d; indented declaration lines %d"
          % (len(anchor_rows), len(got), sum(bool(r.get("in_cone")) for r in got), len(sources), indented))
    for r in anchor_rows:
        if not r["resolved"]:
            print("  unresolved", r["id"], r["column"], r["path"], r["line"], r["reason"])
    return 0


def cell(r):
    if r is None:
        return "| | | | | | |"
    if not r["resolved"]:
        return "| not resolved | | | | | %s:%d |" % (r["path"].rsplit("/", 1)[-1], r["line"])
    if not r.get("in_cone"):
        return "| `%s` | %s | | | | |" % (r["declaration"], "no" if r.get("in_cone") is False else "not placed")
    return "| `%s` | yes | %s | %d | `%s` | %s |" % (
        r["declaration"], format(r["region"], ","), r["depth"], r["immediate_dominator"],
        "yes" if r["on_trunk"] else "no")


def report(res):
    links, rows = res["links"], res["anchors"]
    got = [r for r in rows if r["resolved"]]
    distinct = {r["decl"]: r for r in got}
    bad = [r for r in rows if not r["resolved"]]
    out = ["Descriptive. The operation labels and their readings are Askianakis's; this file only places his anchors "
           "on our map.", "", "# Askianakis crosswalk", "",
           "4 December 2026, Claude Code (JOB 132). Tool: `tools/askianakis_crosswalk.py`; full output, with the",
           "operation names, in [askianakis-crosswalk.json](askianakis-crosswalk.json). Not pre-registered, not a test.",
           "",
           "**The %d rows of the paper's inventory are worked examples** (%d distinct ordered pairs of anchors), not a"
           % (res["inventory_rows"], res["inventory_distinct_pairs"]),
           "map of the whole proof.", "",
           "## Inputs", "",
           "- Paper: arXiv 2612.00887v1, sha256 `%s`. Its ancillary files were not fetched." % res["pdf_sha256"],
           "- Ledger: `leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis` at `5368c189c53ad0b3e8dde49133a58ae754a31fa1`,",
           "  `data/operations.csv`, sha256 `%s`, %d records." % (res["ledger_sha256"], res["ledger_records"]),
           "- Source: our archive (sha256 `%s`); the %d files used were checked against" % (res["archive_sha256"],
                                                                                       res["files_extracted"]),
           "  the blob ids of commit `40e56bab` (see `source-check`).",
           "- Index fingerprint `%s`; spine tree sha256 `%s`." % (res["index_fingerprint"], res["tree_sha256"]), "",
           "## The paper's links against the ledger (a rerun of Dot's claim)", "",
           "Appendix B, pages 19-21: %d rows, %d distinct IDs%s. In **%d of %d** rows the paper's one Lean link equals"
           % (links["rows_on_pages"], links["distinct_ids"],
              ", the same IDs as the ledger's A and G rows" if links["ids_equal_the_ledgers_A_and_G_rows"] else
              ", NOT the ledger's A and G rows", links["producers_agreeing"], links["rows_on_pages"]),
           "the ledger's `producer_source`. %d Lean links on those pages fall in no row. The appendix links producers;"
           % len(links["lean_links_in_no_row"]),
           "consumers are in the ledger only.", ""]
    out += ["- `%s`: paper %s, ledger %s" % (j["id"], j["paper_links"], j["ledger_producer"])
            for j in links["rows"] if not j["agrees"]]
    out += ["## Anchors", "",
            "%d file-and-line anchors in the ledger's two columns; **%d resolved** to a declaration of the index, %d "
            "not." % (len(rows), len(got), len(bad)),
            "They name %d distinct declarations: %d in `riemannHypothesis`'s cone, %d on the trunk." % (
                len(distinct), sum(bool(r.get("in_cone")) for r in distinct.values()),
                sum(bool(r.get("on_trunk")) for r in distinct.values())),
            "%d further entries of those columns are not anchors into this commit." % len(res["not_anchors"]),
            "For %d of the %d resolved anchors the anchor's own line holds the declaration's last name." % (
                sum(r["name_on_the_line"] for r in got), len(got)), "",
            "A region is itself and everything only it leads to; depth counts from `riemannHypothesis`; the trunk follows",
            "the largest child while it holds at least half of its parent's region:",
            "", "`" + "` → `".join(res["trunk"]) + "`.", "",
            "### Anchors that did not resolve", ""]
    out += ["- `%s` %s: `%s` line %d: %s%s" % (r["id"], r["column"], r["path"], r["line"], r["reason"],
                                             " (name built: `%s`)" % ".".join(str(p) for p in r["name_parts"])
                                             if "name_parts" in r else "") for r in bad] or ["- none"]
    out += ["", "### Entries that are not anchors into commit 40e56bab", ""]
    out += ["- `%s` %s: %s: `%s`" % (r["id"], r["column"][:-7], r["reason"], r["value"]) for r in res["not_anchors"]] \
        or ["- none"]
    pairs = {}
    for r in rows:
        pairs.setdefault(r["id"], {})[r["column"]] = r
    for column in ("producer", "consumer"):
        out += ["", "## %ss" % column.capitalize(), "",
                "| ID | declaration | in cone | region | depth | immediate dominator | on trunk |",
                "|---|---|---|---:|---:|---|---|"]
        out += ["| %s %s" % (i, cell(v[column])) for i, v in pairs.items() if column in v]
    if res["samples"]:
        out += ["", "## Dot's sample rows", ""]
        for s in res["samples"]:
            for r in s["rows"]:
                out.append("- `%s`, %s: %s; shared columns differing: %s%s" % (
                    s["file"], r["id"],
                    "whole record identical to the ledger's, byte for byte: %s"
                    % ("yes" if r["whole_record_identical_to_the_ledger"] else "no")
                    if s["same_columns_as_the_ledger"] else "has further columns, so compared column by column",
                    ", ".join(r["shared_columns_differing"]) or "none",
                    "; `prerequisite_id` %s, `consumer_id` %s, as given (the file does not say what they number)" % (
                        r["as_given"]["prerequisite_id"], r["as_given"]["consumer_id"])
                    if "prerequisite_id" in r["as_given"] else ""))
        out += ["", "The full arXiv `operations.csv` was not in the inbox and was not used."]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
