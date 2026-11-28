#!/usr/bin/env python3
"""Write an export stored on the shelf to stdout, checking every page's
fingerprint as it goes. For feeding tools that read plain text from stdin
(for example a second, compiled index builder).

    python -I tools/shelf_cat.py --store D:/rh-shelf [--pages PAGE_TABLE] | some-tool

Without --pages it uses the page table in STORE/ingest.json. Stops with exit
code 2, after writing nothing more, if a page does not match its fingerprint.
Standard library only.
"""
import argparse
import hashlib
import json
import os
import sys
import zlib


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--store", required=True)
    ap.add_argument("--pages")
    a = ap.parse_args(argv)
    packed = os.path.exists(os.path.join(a.store, "PACKED"))

    def obj(h):
        with open(os.path.join(a.store, "objects", h[:2], h[2:]), "rb") as f:
            b = f.read()
        if packed:
            b = zlib.decompress(b)
        if hashlib.sha256(b).hexdigest() != h:
            raise ValueError("object %s does not match its fingerprint" % h)
        return b

    table_hash = a.pages
    if not table_hash:
        with open(os.path.join(a.store, "ingest.json"), "rb") as f:
            table_hash = json.loads(f.read().decode("utf-8"))["page_table"]
    try:
        t = json.loads(obj(table_hash).decode("utf-8"))
        out = sys.stdout.buffer
        n = 0
        for h in t["pages"]:
            b = obj(h)
            out.write(b)
            n += len(b)
        out.flush()
    except (ValueError, OSError) as e:
        sys.stderr.write("STOPPED: %s\n" % e)
        return 2
    if n != t["length"]:
        sys.stderr.write("STOPPED: pages hold %d bytes, the table says %d\n" % (n, t["length"]))
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
