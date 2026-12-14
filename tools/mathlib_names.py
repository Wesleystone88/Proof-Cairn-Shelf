#!/usr/bin/env python3
"""A names-only shelf for Mathlib, from the declaration data its documentation site publishes (STAGE5.md, version 1).

    python -I tools/mathlib_names.py --data declaration-data.bmp --sha256 HEX --commit HEX40 \\
        --toolchain leanprover/lean4:vX --fetched YYYY-MM-DD --by HANDLE [--root REPO]

Despite its name the data file is JSON. Every declaration whose page is one of Mathlib's own modules is listed, in
one gzip file per section (`Mathlib.<second part of the module path>`): module, name, kind, tab-separated, sorted.
It writes shelves/mathlib-names@<12 digits>/ (shelf.json, names/, items/) and refuses a data file whose SHA-256 is
not the one given, or a shelf folder that is already there. Output depends only on the arguments and the data.

The names are Mathlib's (Apache-2.0). The list is what the site publishes, not every constant of the library. Nothing
here is exported, fingerprinted or checked, and each item says so. Standard library only; fetches nothing.
"""
import argparse
import collections
import gzip
import hashlib
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import catalog as C  # noqa: E402

ONLY = C.NAMES_ONLY
REPO_URL = "https://github.com/leanprover-community/mathlib4"
DATA_URL = "https://leanprover-community.github.io/mathlib4_docs/declarations/declaration-data.bmp"


def sections_of(record):
    """{section: sorted [(module, name, kind)]} for the declarations in Mathlib's own modules."""
    out = collections.defaultdict(list)
    for name, entry in record["declarations"].items():
        page = entry["docLink"].split(".html#", 1)[0]
        if page.startswith("./"):
            page = page[2:]
        parts = page.split("/")
        if parts[0] != "Mathlib":
            continue
        row = (".".join(parts), name, entry["kind"])
        if any(c in field for field in row for c in "\t\r\n"):
            raise C.CatalogError("a name, module or kind holds a tab or a line break: %r" % name[:80])
        out[".".join(parts[1:2]) or "Mathlib"].append(row)
    return {section: sorted(rows) for section, rows in out.items()}


def packed(rows):
    buf = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", fileobj=buf, mtime=0, compresslevel=9) as f:
        f.write("".join("%s\t%s\t%s\n" % row for row in rows).encode("utf-8"))
    return buf.getvalue()


def build(a):
    with open(a.data, "rb") as f:
        raw = f.read()
    C.need(hashlib.sha256(raw).hexdigest() == a.sha256, "data", "its SHA-256 is not the one given")
    C.need(re.match(r"^[0-9a-f]{40}$", a.commit), "commit", "not 40 hex digits")
    slug = "mathlib-names@%s" % a.commit[:12]
    folder = os.path.join(a.root, "shelves", slug)
    C.need(not os.path.exists(folder), slug, "the shelf folder is already there")
    found = sections_of(json.loads(raw.decode("utf-8")))
    C.need(found, "data", "no declaration of a Mathlib module")

    shelf = {"schema": 1, "kind": "shelf", "slug": slug,
             "title": "Mathlib, names only (catalogue version 1): %s" % ONLY,
             "source": {"repo": REPO_URL, "commit": a.commit, "declarations_url": DATA_URL,
                        "declarations_sha256": a.sha256, "fetched": a.fetched},
             "toolchain": a.toolchain}
    C.write(os.path.join(folder, "shelf.json"), C.canon(shelf))
    shelf_hash = C.sha_bytes(C.canon(shelf))
    for section in sorted(found):
        rows = found[section]
        data = packed(rows)
        digest = C.sha_bytes(data)
        full = section if section == "Mathlib" else "Mathlib." + section
        modules = len({r[0] for r in rows})
        path = "shelves/%s/names/%s.tsv.gz" % (slug, section)
        C.write(os.path.join(a.root, path), data)
        item = {"schema": 1, "kind": "manifest", "shelf": shelf_hash, "item_kind": "names", "payload": digest,
                "title": "%s (%s declarations, %s modules): %s" % (full, format(len(rows), ","),
                                                                  format(modules, ","), ONLY),
                "size_bytes": len(data), "media_type": "application/gzip", "contributor": a.by, "date": a.fetched,
                "context": "%s. From the declaration data of Mathlib's documentation site, fetched %s; Mathlib %s; "
                           "%s. Columns: module, name, kind." % (ONLY, a.fetched, a.commit, a.toolchain),
                "run": None, "inputs": [a.sha256], "origin": "external", "locations": [{"path": path}],
                "level": "SINGLE-RUN"}
        C.check_item(item, path)
        C.write(os.path.join(folder, "items", "names-%s.json" % digest[:12]), C.canon(item))
    return slug, len(found), sum(len(r) for r in found.values()), len({r[0] for v in found.values() for r in v})


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for name in ("data", "sha256", "commit", "toolchain", "fetched", "by"):
        ap.add_argument("--" + name, required=True)
    ap.add_argument("--root", default=os.path.dirname(HERE))
    a = ap.parse_args(argv)
    try:
        print("%s: %d sections, %d declarations in %d modules" % build(a))
    except C.CatalogError as e:
        sys.stderr.write("REFUSED: %s\n" % e)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
