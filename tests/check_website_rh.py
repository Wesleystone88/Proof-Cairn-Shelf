#!/usr/bin/env python3
"""The website's RH page (docs/rh/) must be a byte-for-byte copy of the Microscope's files, and reachable.

    python -I tests/check_website_rh.py

The site serves docs/, so the page is copied there. This fails if a copy differs from its source, if docs/rh/ holds a
file that is not one of the four, if the page asks for a file that was not copied, or if the front page does not link
to it. Standard library only.
"""
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(REPO, "samples", "proof-microscope")
SITE = os.path.join(REPO, "docs", "rh")
COPIES = {"index.html": "rh.html", "microscope.css": "microscope.css", "microscope.js": "microscope.js",
          "data/rh-main-chain.js": "data/rh-main-chain.js"}


def read(*parts):
    with open(os.path.join(*parts), "rb") as f:
        return f.read()


def main():
    problems = []
    for copy, source in sorted(COPIES.items()):
        if not os.path.isfile(os.path.join(SITE, copy)):
            problems.append("docs/rh/%s is missing" % copy)
        elif read(SITE, copy) != read(SOURCE, source):
            problems.append("docs/rh/%s differs from samples/proof-microscope/%s: copy it again" % (copy, source))
    held = {os.path.relpath(os.path.join(d, f), SITE).replace(os.sep, "/")
            for d, _, files in os.walk(SITE) for f in files}
    for extra in sorted(held - set(COPIES)):
        problems.append("docs/rh/%s is not one of the four copies" % extra)
    page = read(SOURCE, "rh.html").decode("utf-8")
    asked = [r for r in re.findall(r'(?:src|href)="([^"#]+)"', page) if not r.startswith("https:")]
    for ref in asked:
        if ref not in COPIES:
            problems.append("the page asks for %s, which is not copied" % ref)
    if 'href="rh/"' not in read(REPO, "docs", "index.html").decode("utf-8"):
        problems.append("the front page does not link to rh/")
    for p in problems:
        print("FAIL " + p)
    print("%d files compared, %d problem(s)" % (len(COPIES), len(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
