#!/usr/bin/env python3
"""Check pinned quotations: does each quoted label appear at the lines, or on the page, that its pin names?

    python -I tools/pin_check.py REPORT.md SOURCES.json --out OUT.json

Written 5 December 2026 by Claude Code, JOB 150 of prompts/CC-15-L5.md. It fetches nothing: SOURCES.json says
where the local copy of each pinned URL and listed file is.

    {"urls":   [{"prefix": URL, "file": PATH} | {"prefix": URL/, "dir": DIR/} | {"prefix": URL/, "git": [REPO, REF, DIR/]}],
     "hashes": {NAME AS LISTED: {"file": PATH} | {"git": [REPO, REF, PATH]} | null}}

ROWS are the lines of every table of REPORT.md that has the columns Declaration, Source, Exact pin, Label as
written. A pin is a link; for a PDF its pages are those written with it (`p. 40`, `pp. 38-40, 60`), else the
URL's `#page=`; for a text file its lines are those written with it (`file.lean:208-214`), else the URL's `#L`.

VERDICTS, for the first link of a row (further links are checked and recorded too):
  match       the label is in the pinned lines or on one of the pinned pages, once runs of white space and
              line breaks are read as one space;
  near-match  found there only after also folding, in this order and as far as needed: typography (Unicode
              compatibility forms, curly quotes, dashes), case, markup characters (* ` \\ { } $), a word
              broken by a hyphen at a line end, all white space. The folds used are named;
  not found   otherwise; the other places of the same file that do hold it are listed.
A verdict says the words are there. It does not say the line is about that declaration, or that the label is
right. Standard library only; PDF text is read with `pdftotext`, which must be on the path.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata

LINK = re.compile(r"\[((?:[^\[\]]|\[[^\]]*\])*)\]\((https?://[^)\s]+)\)")
COLUMNS = ["declaration", "source", "exact pin", "label as written"]


def rows_of(report):
    """[(line number, the heading above, declaration, source, pin cell, label)]"""
    out, inside, group = [], False, ""
    for number, line in enumerate(report.split("\n"), 1):
        if line.startswith("#"):
            group, inside = line.lstrip("# ").strip(), False
            continue
        if not line.startswith("|"):
            inside = False
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if [c.lower() for c in cells] == COLUMNS:
            inside = True
            continue
        if not inside or set("".join(cells)) <= set("-: "):
            continue
        if len(cells) != 4:
            raise SystemExit("line %d of the report: a row of %d cells" % (number, len(cells)))
        label = cells[3]
        if label.startswith("“") and label.endswith("”"):
            label = label[1:-1]
        out.append((number, group, cells[0], cells[1], cells[2], label))
    return out


def spans(text):
    """"38–40, 60" -> [38, 39, 40, 60]"""
    out = []
    for piece in re.split(r"\s*,\s*", text.strip()):
        a, _, b = piece.replace("–", "-").partition("-")
        out += list(range(int(a), int(b or a) + 1))
    return out


def pins_of(cell):
    found, links = [], list(LINK.finditer(cell))
    for k, m in enumerate(links):
        text, url = m.group(1), m.group(2)
        after = cell[m.end():links[k + 1].start() if k + 1 < len(links) else len(cell)]
        base, _, fragment = url.partition("#")
        pdf = base.endswith(".pdf") or "arxiv.org/pdf/" in base
        pin = {"url": url, "base": base}
        if pdf:
            wrote = re.search(r"\bpp?\.\s*(\d+(?:\s*[-–]\s*\d+)?(?:\s*,\s*\d+(?:\s*[-–]\s*\d+)?)*)", text) or \
                re.search(r"\bpp?\.\s*(\d+(?:\s*[-–]\s*\d+)?(?:\s*,\s*\d+(?:\s*[-–]\s*\d+)?)*)", after)
            frag = re.fullmatch(r"page=(\d+)", fragment)
            pin.update(kind="pages", written=spans(re.sub(r"\s*([-–])\s*", r"\1", wrote.group(1))) if wrote else None,
                       fragment=[int(frag.group(1))] if frag else None)
        else:
            wrote = None
            for piece in (text, after):
                wrote = wrote or re.search(r"\.(?:lean|md|tex|csv)`?:(\d+)(?:[-–](\d+))?", piece)
            frag = re.fullmatch(r"L(\d+)(?:-L(\d+))?", fragment)
            ln = re.fullmatch(r"\s*`?L(\d+)`?\s*", text.rsplit(",", 1)[-1])
            if not wrote and ln:
                wrote = ln
            pin.update(kind="lines", written=[int(wrote.group(1)), int(wrote.group(2) if wrote.lastindex and
                       wrote.lastindex > 1 and wrote.group(2) else wrote.group(1))] if wrote else None,
                       fragment=[int(frag.group(1)), int(frag.group(2) or frag.group(1))] if frag else None)
        found.append(pin)
    return found


# ---------------------------------------------------------------- matching
def squeeze(s):
    return " ".join(s.split())


QUOTES = {0x2018: "'", 0x2019: "'", 0x201C: '"', 0x201D: '"', 0x2010: "-", 0x2011: "-", 0x2012: "-", 0x2013: "-",
          0x2014: "-", 0x2212: "-", 0x00AD: None}
FOLDS = [("typography", lambda s: unicodedata.normalize("NFKC", s).translate(QUOTES)),
         ("case", str.casefold),
         ("markup", lambda s: re.sub(r"[*`\\{}$]", "", s)),
         ("line-end hyphen", lambda s: re.sub(r"(?<=\w)-[ \t]*\n\s*(?=\w)", "", s)),
         ("white space", lambda s: "".join(s.split()))]


def holds(region, label):
    """None if not there; [] for a match; else the names of the folds it took."""
    if squeeze(label) in squeeze(region):
        return []
    used, a, b = [], region, label
    for name, fold in FOLDS:
        a2, b2 = fold(a), fold(b)
        if a2 != a or b2 != b:
            used.append(name)
        a, b = a2, b2
        if squeeze(b) and squeeze(b) in squeeze(a):
            return used
    return None


class Sources:
    def __init__(self, config):
        self.config, self.cache = config, {}

    def read(self, spec):
        if spec is None:
            return None
        if "file" in spec:
            if not os.path.isfile(spec["file"]):
                return None
            with open(spec["file"], "rb") as f:
                return f.read()
        repo, ref, path = spec["git"]
        p = subprocess.run(["git", "-c", "safe.directory=" + repo, "-C", repo, "show", "%s:%s" % (ref, path)],
                           capture_output=True)
        return p.stdout if p.returncode == 0 else None

    def of_url(self, base):
        if base in self.cache:
            return self.cache[base]
        data = None
        for entry in self.config["urls"]:
            prefix = entry["prefix"]
            if base == prefix and ("file" in entry or "git" in entry):
                data = self.read(entry)
                break
            if prefix.endswith("/") and base.startswith(prefix):
                rest = base[len(prefix):]
                if ".." in rest.split("/"):
                    continue
                if "dir" in entry:
                    data = self.read({"file": entry["dir"] + rest})
                else:
                    repo, ref, folder = entry["git"]
                    data = self.read({"git": [repo, ref, folder + rest]})
                break
        self.cache[base] = data
        return data


def pages_of(data):
    """the PDF's pages, each as pdftotext reads it in its two layouts"""
    exe = shutil.which("pdftotext")
    if not exe:
        raise SystemExit("pdftotext is not on the path")
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "x.pdf")
        with open(path, "wb") as f:
            f.write(data)
        both = []
        for mode in ("-layout", "-raw"):
            p = subprocess.run([exe, "-enc", "UTF-8", mode, path, "-"], capture_output=True)
            if p.returncode:
                raise SystemExit("pdftotext failed: %s" % p.stderr.decode("utf-8", "replace")[:300])
            pages = p.stdout.decode("utf-8", "replace").replace("\r", "").split("\f")
            both.append(pages[:-1] if pages and not pages[-1].strip() else pages)
    return [list(x) for x in zip(*both)]


def best(verdicts):
    found = [v for v in verdicts if v is not None]
    return min(found, key=len) if found else None


def line_places(lines, label):
    """the shortest runs of lines (at most eight) that hold the label as a match or near-match"""
    out = []
    for i in range(len(lines)):
        for j in range(i, min(i + 8, len(lines))):
            if holds("\n".join(lines[i:j + 1]), label) is not None:
                if holds("\n".join(lines[i + 1:j + 1]), label) is None:
                    out.append("%d" % (i + 1) if i == j else "%d-%d" % (i + 1, j + 1))
                break
    return out


def check_pin(pin, label, sources, pdfs):
    data = sources.of_url(pin["base"])
    if data is None:
        return dict(pin, verdict="not checked: no local copy")
    out = dict(pin, sha256=hashlib.sha256(data).hexdigest())
    want = pin["written"] or pin["fragment"]
    if pin["written"] and pin["fragment"]:
        agree = pin["fragment"][0] in pin["written"] if pin["kind"] == "pages" else pin["written"] == pin["fragment"]
        if not agree:
            out["pin_disagrees_with_its_url"] = True
    if not want:
        return dict(out, verdict="not checked: the pin names no %s" % pin["kind"])
    if pin["kind"] == "pages":
        if pin["base"] not in pdfs:
            pdfs[pin["base"]] = pages_of(data)
        pages = pdfs[pin["base"]]
        at = {n: best(holds(t, label) for t in pages[n - 1]) for n in want if 1 <= n <= len(pages)}
        got = best(at.values())
        out.update(pages_in_file=len(pages), found_on=[n for n, v in at.items() if v is not None],
                   not_on=[n for n in want if at.get(n) is None])
        if got is None:
            out["elsewhere"] = [str(n) for n, both in enumerate(pages, 1)
                                if best(holds(t, label) for t in both) is not None]
    else:
        lines = data.decode("utf-8").split("\n")
        a, b = want
        got = holds("\n".join(lines[a - 1:b]), label) if 1 <= a <= b <= len(lines) else None
        if got is None:
            out["elsewhere"] = line_places(lines, label)
    out["verdict"] = "not found" if got is None else "match" if not got else "near-match"
    out["differs"] = got or []
    return out


def hash_list(report, config, sources):
    m = re.search(r"(?ms)^#+ Source SHA-256\s*?\n.*?^```[a-z]*\n(.*?)^```", report)
    out = []
    for line in (m.group(1).split("\n") if m else []):
        if not line.strip():
            continue
        listed, name = line.split(None, 1)
        name = name.strip()
        data = sources.read(config["hashes"].get(name))
        row = {"name": name, "listed": listed}
        if data is None:
            row["verdict"] = "not fetched"
        else:
            row["ours"] = hashlib.sha256(data).hexdigest()
            row["verdict"] = "equal" if row["ours"] == listed else "differs" if len(listed) == 64 else \
                "differs (the listed value has %d characters)" % len(listed)
        out.append(row)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("report")
    ap.add_argument("sources")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    with open(a.report, "rb") as f:
        raw = f.read()
    report = raw.decode("utf-8").replace("\r\n", "\n")
    with open(a.sources, encoding="utf-8") as f:
        config = json.load(f)
    sources, pdfs, rows = Sources(config), {}, []
    for number, group, decl, source, cell, label in rows_of(report):
        pins = [check_pin(p, label, sources, pdfs) for p in pins_of(cell)]
        rows.append({"report_line": number, "group": group, "declaration": decl, "source": source, "label": label,
                     "pins": pins, "verdict": pins[0]["verdict"] if pins else "not checked: no link"})
    res = {"report_sha256": hashlib.sha256(raw).hexdigest(), "rows": rows,
           "hashes": hash_list(report, config, sources)}
    with open(a.out, "x", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
        f.write("\n")
    for key, items in (("rows", rows), ("hashes", res["hashes"])):
        tally = {}
        for r in items:
            tally[r["verdict"]] = tally.get(r["verdict"], 0) + 1
        print(key, len(items), tally)
    for r in rows:
        for p in r["pins"]:
            if p.get("pin_disagrees_with_its_url"):
                shown = lambda v: "%d" % v[0] if v[0] == v[-1] else "%d-%d" % (v[0], v[-1])
                print("report line %d: written %s %s, link says %s (%s)" % (
                    r["report_line"], p["kind"], shown(p["written"]), shown(p["fragment"]), p["verdict"]))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
