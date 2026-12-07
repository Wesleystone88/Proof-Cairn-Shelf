#!/usr/bin/env python3
"""tools/pin_check.py on hand-made rows: one whose quote is at the pinned lines, one whose quote is on a
different line (it must not pass), one that differs only in case; a pinned page of a tiny hand-made PDF
and a wrong page; and a list of sha256 values (one right, one wrong, one for a file not fetched).

    python -I tests/check_pins.py
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(os.path.dirname(HERE), "tools", "pin_check.py")
failures = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        failures.append(what)


SOURCE = ("/-- A first theorem: widgets are\n"     # 1
          "round. -/\n"                            # 2
          "theorem a : True := trivial\n"          # 3
          "\n"                                     # 4
          "/-- Gadgets are square. -/\n"           # 5
          "theorem b : True := trivial\n")         # 6


def tiny_pdf(pages):
    """a minimal PDF, one line of text on each page"""
    kids = " ".join("%d 0 R" % (4 + 2 * i) for i in range(len(pages)))
    objs = ["<< /Type /Catalog /Pages 2 0 R >>", "<< /Type /Pages /Kids [ %s ] /Count %d >>" % (kids, len(pages)),
            "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"]
    for i, text in enumerate(pages):
        stream = "BT /F1 12 Tf 72 700 Td (%s) Tj ET" % text
        objs.append("<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R >> >> "
                    "/Contents %d 0 R >>" % (5 + 2 * i))
        objs.append("<< /Length %d >>\nstream\n%s\nendstream" % (len(stream), stream))
    out, at = b"%PDF-1.4\n", []
    for n, body in enumerate(objs, 1):
        at.append(len(out))
        out += ("%d 0 obj\n%s\nendobj\n" % (n, body)).encode("ascii")
    start = len(out)
    out += ("xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1)).encode("ascii")
    out += "".join("%010d 00000 n \n" % p for p in at).encode("ascii")
    out += ("trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objs) + 1, start)).encode("ascii")
    return out


def row(decl, url, shown, label):
    return "| `%s` | a docstring | [x, %s](%s) | “%s” |\n" % (decl, shown, url, label)


def main():
    check(os.path.isfile(TOOL), "tools/pin_check.py is there")
    if failures:
        print("%d failure(s)" % len(failures))
        return 1
    with tempfile.TemporaryDirectory() as tmp:
        src, pdf = os.path.join(tmp, "src.lean"), os.path.join(tmp, "doc.pdf")
        with open(src, "wb") as f:
            f.write(SOURCE.encode("utf-8"))
        with open(pdf, "wb") as f:
            f.write(tiny_pdf(["Nothing to see here", "Lifts are long and thin"]))
        good = hashlib.sha256(SOURCE.encode("utf-8")).hexdigest()
        u, p = "https://example.org/src.lean", "https://example.org/doc.pdf"
        report = ("# r\n\n## A. Human labels\n\n### One group\n\n"
                  "| Declaration | Source | Exact pin | Label as written |\n|---|---|---|---|\n"
                  + row("a", u + "#L1-L2", "`src.lean:1-2`", "widgets are round.")
                  + row("b", u + "#L1-L2", "`src.lean:1-2`", "Gadgets are square.")
                  + row("c", u + "#L5", "`src.lean:5`", "gadgets are Square")
                  + row("d", u + "#L5", "`src.lean:5`", "Gadgets are round.")
                  + row("g", u + "#L2", "`src.lean:5`", "Gadgets are square.")
                  + (row("e", p + "#page=2", "`doc.pdf` p. 2", "Lifts are long") if shutil.which("pdftotext") else "")
                  + (row("f", p + "#page=1", "`doc.pdf` p. 1", "Lifts are long") if shutil.which("pdftotext") else "")
                  + "\n## B. Open steps\n\n### Source SHA-256\n\n```text\n"
                  + good + "  src.lean\n" + "0" * 64 + "  wrong.lean\n" + "1" * 64 + "  absent.lean\n"
                  + good[:-1] + "  short.lean\n```\n")
        config = {"urls": [{"prefix": u, "file": src}, {"prefix": p, "file": pdf}],
                  "hashes": {"src.lean": {"file": src}, "wrong.lean": {"file": src}, "absent.lean": None,
                             "short.lean": {"file": src}}}
        rp, cp, op = (os.path.join(tmp, n) for n in ("report.md", "sources.json", "out.json"))
        with open(rp, "w", encoding="utf-8", newline="\n") as f:
            f.write(report)
        with open(cp, "w", encoding="utf-8") as f:
            json.dump(config, f)
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", TOOL, rp, cp, "--out", op], capture_output=True,
                           text=True, encoding="utf-8", errors="replace")
        check(r.returncode == 0, "the checker runs %s" % r.stderr[-600:])
        if r.returncode:
            print("%d failure(s)" % len(failures))
            return 1
        with open(op, encoding="utf-8") as f:
            res = json.load(f)
        rows = {x["declaration"]: x for x in res["rows"]}
        check(rows["`a`"]["verdict"] == "match", "a quote over the two pinned lines matches: %s" % rows["`a`"]["verdict"])
        b = rows["`b`"]
        check(b["verdict"] == "not found", "a quote on a different line does not pass: %s" % b["verdict"])
        check(b["pins"][0]["elsewhere"] == ["5"], "and where it is is said: %s" % b["pins"][0]["elsewhere"])
        c = rows["`c`"]
        check(c["verdict"] == "near-match" and "case" in c["pins"][0]["differs"],
              "a difference of case is a near-match and is named: %s %s" % (c["verdict"], c["pins"][0]["differs"]))
        check(rows["`d`"]["verdict"] == "not found" and rows["`d`"]["pins"][0]["elsewhere"] == [],
              "words from two places are not a quote: %s" % rows["`d`"])
        g = rows["`g`"]
        check(g["verdict"] == "match" and g["pins"][0].get("pin_disagrees_with_its_url") is True,
              "written line 5 holds the quote while the link goes to line 2: %s" % g["pins"][0])
        said = [x for x in r.stdout.splitlines() if "link" in x]
        check(len(said) == 1 and "written lines 5" in said[0] and "link says 2" in said[0],
              "and the checker reports that mismatch, though the quote holds: %s" % said)
        if "`e`" in rows:
            check(rows["`e`"]["verdict"] == "match", "a quote on the pinned page: %s" % rows["`e`"])
            check(rows["`f`"]["verdict"] == "not found" and rows["`f`"]["pins"][0]["elsewhere"] == ["2"],
                  "a quote on another page does not pass: %s" % rows["`f`"])
        else:
            print("SKIP the two PDF rows: no pdftotext")
        h = {x["name"]: x["verdict"] for x in res["hashes"]}
        check(h == {"src.lean": "equal", "wrong.lean": "differs", "absent.lean": "not fetched",
                    "short.lean": "differs (the listed value has 63 characters)"}, "the sha256 list: %s" % h)
    print("%d failure(s)" % len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
