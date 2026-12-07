#!/usr/bin/env python3
"""tools/open_steps.py on a tiny made-up ledger, crosswalk, report, TeX file and two documents given as text with
form feeds between pages: only the exact open statuses are taken; a row anchored in the indexed tree gets the
crosswalk's placement; a row anchored elsewhere is a pointer only; a hypothesis whose label is not at the pinned
lines fails its spot check; hypotheses are never placed.

    python -I tests/check_open_steps.py
"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(os.path.dirname(HERE), "tools", "open_steps.py")
failures = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        failures.append(what)


IN = "https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/"
OUT = "https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/"
MS = "https://github.com/a/m/blob/c/"
LEDGER = ("id,route,name,reconstruction_status,producer_source,consumer_source\n"
          "G01,r,One,scope,%(i)ssrc/A.lean#L4,%(i)ssrc/B.lean#L7\n"
          "G02,r,Two,derived,%(i)ssrc/A.lean#L9,%(i)ssrc/B.lean#L9\n"
          "G03,r,Three,open question,%(i)ssrc/A.lean#L9,%(i)ssrc/B.lean#L9\n"
          "C01,r,Four,open at stated scope,%(o)sA.lean#L1-L2,%(o)sB.lean#L3-L4\n") % {"i": IN, "o": OUT}


def report():
    b1 = ["## B1. Rows", "", "| ID | Title | Ledger status and pin | Appendix B | Producer | Consumer |", "|-|-|-|-|-|-|"]
    for ident, title, status, line, base, a, b in (
            ("G01", "One", "scope", 2, IN, "src/A.lean#L4", "src/B.lean#L7"),
            ("C01", "Four", "open at stated scope", 5, OUT, "A.lean#L1-L2", "B.lean#L3-L4")):
        b1.append("| %s | %s | [`%s`, L%d](https://x/operations.csv#L%d) | Ledger only | [`a`](%s%s) | [`b`](%s%s) |"
                  % (ident, title, status, line, line, base, a, base, b))
    b2 = ["## B2. Hypotheses", "", "| Hypothesis | TeX label | Open marker | Manuscript pin | Direct | Ledger |",
          "|-|-|-|-|-|-|"]
    for number, label, page, a, b in (("1.1", "hyp:good", 2, 2, 4), ("1.2", "hyp:moved", 2, 1, 1)):
        b2.append("| [%s](%smain.pdf#page=%d) | `%s` | `openinputB` | [`s.tex:%d–%d`](%sJustRH/s.tex#L%d-L%d) "
                  "| None identified | [l](%sledger.md#L1) |" % (number, MS, page, label, a, b, MS, a, b, MS))
    b2 += ["", "Separate placeholders:", "", "| Manuscript pointer | Lean declaration |", "|-|-|",
           "| [Section 2](%sJustRH/s2.tex#L9) | [`N.x`, C.lean:1–2](%sC.lean#L1-L2) |" % (MS, MS), ""]
    b3 = ["## B3. Other", "", "| Pointer | Source pin | Description |", "|-|-|-|",
          "| Eq. (A) | [p. 1](https://x/p#page=1); [Corollary 5.2, p. 2](https://x/p#page=2) | A bound. |", "",
          "## Reproduction"]
    return "\n".join(b1 + [""] + b2 + b3) + "\n"


def main():
    with tempfile.TemporaryDirectory() as tmp:
        def put(name, text):
            path = os.path.join(tmp, name)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            return path

        anchor = lambda column, path, line, region: {
            "id": "G01", "column": column, "path": path, "line": line, "resolved": True, "in_index": True,
            "in_cone": True, "declaration": "N." + column, "region": region, "depth": 3,
            "immediate_dominator": "N.up", "on_trunk": False}
        cross = {"commit": "40e56bab026552e089d7afcfeff08d2defb9c005", "ledger_sha256": "", "index_fingerprint": "f",
                 "tree_sha256": "t", "anchors": [anchor("producer", "src/A.lean", 4, 11),
                                                 anchor("consumer", "src/B.lean", 7, 22)]}
        import hashlib
        cross["ledger_sha256"] = hashlib.sha256(LEDGER.encode()).hexdigest()
        paths = [put("report.md", report()), "--ledger", put("operations.csv", LEDGER),
                 "--crosswalk", put("cross.json", json.dumps(cross)),
                 "--tex", os.path.dirname(put("tex/s.tex", "x\n\\begin{hypothesis}[\\openinputB]\\label{hyp:good}\n"
                                                           "y\n\\end{hypothesis}\n")),
                 "--manuscript", put("main.txt", "one\fHypothesis 1.1 (x). y\nHypothesis 1.2 z\f"),
                 "--holtz", put("holtz.txt", "  a = b      (A)\fCorollary 5.2 (c). If (A)\f"),
                 "--spot", "1.1,1.2", "--out", os.path.join(tmp, "o.json"), "--md", os.path.join(tmp, "o.md")]
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", TOOL] + paths, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        check(r.returncode == 0, "it runs %s" % r.stderr[-800:])
        if r.returncode:
            print("%d failure(s)" % len(failures))
            return 1
        with open(os.path.join(tmp, "o.json"), encoding="utf-8") as f:
            res = json.load(f)
        with open(os.path.join(tmp, "o.md"), encoding="utf-8") as f:
            md = f.read()
        a = res["askianakis"]
        check([x["id"] for x in a["rows"]] == ["G01", "C01"] and a["ids_equal_the_reports"] is True
              and a["disagreements"] == [], "only the exact statuses: %s %s" % ([x["id"] for x in a["rows"]],
                                                                          a["disagreements"]))
        g, c = a["rows"]
        check(g["producer"]["region"] == 11 and g["consumer"]["region"] == 22 and g["placed"] is True,
              "placed from the crosswalk: %s" % g)
        check(c["placed"] is False and "region" not in c["producer"] and c["producer"]["url"].startswith(OUT),
              "anchored outside the indexed tree, a pointer only: %s" % c)
        j = res["justrh"]
        check(len(j["rows"]) == 2 and [s["holds"] for s in j["spot_checks"]] == [True, False]
              and all("region" not in x for x in j["rows"]) and len(j["lean_placeholders"]) == 1,
              "two hypotheses, one spot check holds, one does not, none placed: %s" % j["spot_checks"])
        check(res["holtz"]["holds"] is True, "the equation and the corollary on their pages: %s" % res["holtz"])
        check(md.startswith("Descriptive. 'Open' is each source's own word; this file only records where those steps "
                            "sit, not whether they are open.\n") and "none of them is placed" in md,
              "the first line, and that none is placed")
    print("%d failure(s)" % len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
