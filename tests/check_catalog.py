#!/usr/bin/env python3
"""Check tools/catalog.py on synthetic records only (no real shelf is touched).

    python -I tests/check_catalog.py

Builds throwaway repositories with two shelves and checks:
 1. building twice, and building a fresh copy, give the same files byte for byte;
 2. check prints OK, MISSING and CORRUPT where they belong, for files, paged
    stores and index folders (a damaged index file is CORRUPT);
 3. a slug clash is refused;
 4. a cut must derive from an export on its own shelf: another shelf's, an answer,
    itself, or no derived_from at all are refused;
 5. no level above what its checks support: a cited check, the maker's own re-run,
    a bare {"outcome": "agree"} or an unknown method never raise a level, a
    mismatch cannot be left at an unmarked level, and a cut is LEAN-CONFIRMED
    only by Lean's own kernel;
 6. cairns follow STONES.md rules 1 and 2: only another person's agreeing check
    makes a stone; the maker's second tool, written test or kernel run reads
    "checked by its maker"; a cited check counts for nobody; a careful mismatch
    is the checker's stone; bringing in an outside file is nobody's stone;
 7. a record that is not exactly canonical (even a trailing newline) is refused;
 8. contributor names that would share a cairn file are refused, and a page whose
    contributor is gone is removed;
 9. the same bytes on two shelves keep their own maker;
10. the committed schema files list the fields and methods the tool enforces;
11. a literally repeated check earns nothing extra: the record is refused, while two
    checks that differ are both counted (Codex's second review, catalogue);
12. a folder whose MANIFEST.json lists no files is never OK as an index, even when
    the item claims exactly those bytes (same review);
14. a shelf may be named by a source commit instead of a Lean version, and then its source must name that commit;
15. a list of names says so: it is refused without "listed by name only: no export, no fingerprint, no check", with
    a check, at another level or unless marked brought in; CATALOG.md gives it no fingerprint;
16. the schema files allow exactly the item kinds and shelf names the tool does.
Cases 4 to 9 include the inputs of Codex's review (2026-11-30).
"""
import hashlib
import io
import json
import os
import shutil
import sys
import tempfile
from contextlib import redirect_stdout

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
import catalog as C        # noqa: E402
import index_read as IR    # noqa: E402
import shelf_stream as SS  # noqa: E402

DAY = "2026-11-30"
TOY, OTHER = "toy@lean-4.33.1", "other@lean-4.36.0"


def put(root, rel, obj, tail=b""):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(C.canon(obj) + tail)


def put_bytes(root, rel, data):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    return hashlib.sha256(data).hexdigest()


def shelf(slug, title):
    return {"schema": 1, "kind": "shelf", "slug": slug, "title": title,
            "source": {"repo": "https://example.org/" + slug}, "toolchain": "leanprover/lean4:v4.33.1"}


def key(slug):
    return C.sha_bytes(C.canon(shelf(slug, slug)))


def item(slug, kind, payload, title, who, level="SINGLE-RUN", **extra):
    it = {"schema": 1, "kind": "manifest", "shelf": key(slug), "item_kind": kind, "payload": payload,
          "title": title, "size_bytes": None, "media_type": "application/octet-stream",
          "contributor": who, "date": DAY, "context": "synthetic", "run": None, "inputs": [],
          "locations": [], "level": level}
    it.update(extra)
    return it


def chk(who, method, outcome="match", **extra):
    c = {"contributor": who, "date": DAY, "method": method, "outcome": outcome, "evidence": "https://example.org/e"}
    c.update(extra)
    return c


def derived(piece):
    return {"piece": piece, "tool": "e" * 64, "rule": "closure", "roots": ["T"]}


def make(root):
    """Two shelves. Returns {name: payload}."""
    for slug in (TOY, OTHER):
        put(root, "shelves/%s/shelf.json" % slug, shelf(slug, slug))
    px = put_bytes(root, "payloads/export.ndjson", b"export bytes\n")
    it = "shelves/%s/items/" % TOY
    put(root, it + "export.json", item(TOY, "export", px, "the export", "alice",
        locations=[{"path": "payloads/export.ndjson"}], checks=[chk("bob", "second tool")]))
    put(root, it + "answer.json", item(TOY, "answer", "a" * 64, "an answer", "alice",
        checks=[chk("alice", "same tool")]))
    put(root, it + "cited.json", item(TOY, "check", "c" * 64, "a cited check", "alice", level="CITED",
        checks=[chk("Sutherland", "reported", "accept")]))
    put(root, it + "cut.json", item(TOY, "cut", "d" * 64, "a cut", "alice", derived_from=derived(px),
        checks=[chk("alice", "kernel", "accept")]))
    put(root, it + "plain.json", item(TOY, "answer", "6" * 64, "an unchecked answer", "alice"))
    put(root, "shelves/%s/items/lost.json" % OTHER, item(OTHER, "export", "b" * 64, "a wrong copy", "carol",
        locations=[{"path": "payloads/export.ndjson"}]))
    return {"export": px}


def snapshot(root):
    out = {}
    for base, _, files in os.walk(root):
        for f in files:
            rel = os.path.relpath(os.path.join(base, f), root).replace(os.sep, "/")
            if rel.startswith(("CATALOG", "cairns/")):
                with open(os.path.join(base, f), "rb") as fh:
                    out[rel] = fh.read()
    return out


def refused(root):
    try:
        C.load(root)
    except C.CatalogError:
        return True
    return False


def checked(root):
    buf = io.StringIO()
    with redirect_stdout(buf):
        bad = C.check(root)
    return bad, buf.getvalue()


class Box:
    """Fresh toy repositories on demand, removed at the end."""

    def __init__(self):
        self.tmp, self.n = tempfile.mkdtemp(), 0

    def new(self):
        self.n += 1
        root = os.path.join(self.tmp, "repo%d" % self.n)
        return root, make(root)

    def refuses(self, rel, obj, tail=b""):
        root, _ = self.new()
        put(root, rel, obj, tail)
        return refused(root)


def t1(box):
    root, _ = box.new()
    C.build(root)
    first = snapshot(root)
    C.build(root)
    fresh, _ = box.new()
    C.build(fresh)
    return first == snapshot(root) == snapshot(fresh) and len(first) >= 4 and not first["CATALOG.json"].endswith(b"\n")


def t2(box):
    root, p = box.new()
    store = SS.PackedStore(os.path.join(root, "store"))
    pages = [store.put(b"page one "), store.put(b"page two")]
    table = store.put_record({"schema": 1, "kind": "pages", "page_size": 9, "pages": pages, "length": 17})
    whole = hashlib.sha256(b"page one page two").hexdigest()
    put(root, "shelves/%s/items/paged.json" % TOY, item(TOY, "export", whole, "paged", "alice",
        locations=[{"store": "store", "page_table": table}]))
    data = b"rows\n"
    entry = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
    manifest = C.canon({"files": {name: entry for name in IR.FILES}, "format": IR.FORMAT})
    mp = put_bytes(root, "index/MANIFEST.json", manifest)
    for name in IR.FILES:
        put_bytes(root, "index/" + name, data)
    put(root, "shelves/%s/items/index.json" % TOY, item(TOY, "index", mp, "an index", "alice",
        locations=[{"path": "index"}]))
    bad, text = checked(root)
    ok = (bad == 1 and "OK       %s" % p["export"][:12] in text and "CORRUPT  %s" % ("b" * 12) in text
          and "MISSING  %s" % ("a" * 12) in text and "OK       %s" % whole[:12] in text
          and "OK       %s" % mp[:12] in text)
    put_bytes(root, "index/" + IR.FILES[1], b"rowz\n")
    bad2, text2 = checked(root)
    return ok and bad2 == 2 and "CORRUPT  %s" % mp[:12] in text2


def t3(box):
    return box.refuses("shelves/toy2@lean-4.33.1/shelf.json", shelf(TOY, "x"))


def t4(box):
    _, p = box.new()
    where = "shelves/%s/items/bad.json" % TOY
    cut = lambda **kw: item(TOY, "cut", "f" * 64, "bad cut", "alice", **kw)  # noqa: E731
    return (box.refuses("shelves/%s/items/bad.json" % OTHER,
                        item(OTHER, "cut", "f" * 64, "x", "carol", derived_from=derived(p["export"])))
            and box.refuses(where, cut())
            and box.refuses(where, cut(derived_from=derived("a" * 64)))
            and box.refuses(where, cut(derived_from=derived("f" * 64)))
            and box.refuses(where, cut(derived_from={"piece": p["export"]})))


def t5(box):
    where = "shelves/%s/items/answer.json" % TOY

    def answer(level, checks):
        return item(TOY, "answer", "a" * 64, "an answer", "alice", level=level, checks=checks)

    cases = [
        answer("REPLICATED", [chk("Sutherland", "reported", "accept")]),
        answer("LEAN-CONFIRMED", [chk("alice", "same tool")]),
        answer("REPLICATED", [chk("alice", "same tool")]),
        answer("REPLICATED", [{"outcome": "agree"}]),
        answer("REPLICATED", [chk("bob", "reproted", blind=True)]),
        answer("REPLICATED", [chk("bob", "second tool")]),            # not blind
        answer("REPLICATED", [chk("alice", "second tool", blind=True)]),  # not another person
        answer("POINT-CHECKED", [chk("bob", "second tool")]),
        answer("SINGLE-RUN", [chk("bob", "second tool", "mismatch")]),
        answer("SINGLE-RUN", [chk("bob", "second tool", evidence="")]),
    ]
    good = [
        answer("REPLICATED", [chk("bob", "second tool", blind=True)]),
        answer("POINT-CHECKED", [chk("bob", "receipt check")]),
        answer("LEAN-CONFIRMED", [chk("alice", "kernel", "accept")]),
        answer("DISPUTED", [chk("bob", "second tool", "mismatch")]),
    ]
    for obj in good:
        root, _ = box.new()
        put(root, where, obj)
        if refused(root):
            return False
    at_cut = "shelves/%s/items/cut.json" % TOY
    for method, level, fine in (("kernel", "LEAN-CONFIRMED", False), ("lean kernel", "LEAN-CONFIRMED", True),
                                ("kernel", "SINGLE-RUN", True)):
        root, p = box.new()
        put(root, at_cut, item(TOY, "cut", "d" * 64, "a cut", "alice", level=level,
            derived_from=derived(p["export"]), checks=[chk("alice", method, "accept")]))
        if refused(root) == fine:
            return False
    return all(box.refuses(where, obj) for obj in cases)


def sections(page):
    """{first word of each heading: its text}."""
    out = {}
    for part in page.split("\n## ")[1:]:
        out[part.split()[0].rstrip(",")] = part
    return out


def t6(box):
    root, _ = box.new()
    put(root, "shelves/%s/items/disputed.json" % TOY, item(TOY, "answer", "1" * 64, "a disputed answer", "alice",
        level="DISPUTED", checks=[chk("dave", "second tool", "mismatch")]))
    put(root, "shelves/%s/items/brought.json" % TOY, item(TOY, "export", "2" * 64, "a brought file", "erin",
        origin="external", checks=[chk("erin", "written test")]))
    put(root, "shelves/%s/items/tested.json" % TOY, item(TOY, "answer", "7" * 64, "a tested answer", "alice",
        checks=[chk("alice", "written test")]))
    shelves, items = C.load(root)
    pages = C.cairns(items, shelves)
    alice, bob, dave, erin = (sections(pages[n]) for n in ("alice", "bob", "dave", "erin"))
    status = {it["title"]: C.standing(it)[0] for it in items}
    return ("the export" in alice["Human"]                      # another person agreed
            and "a tested answer" in alice["Checked"] and "a cut" in alice["Checked"]
            and "a tested answer" not in alice["Human"] and "a cut" not in alice["Human"]
            and "an answer" in alice["Laid"] and "an unchecked answer" in alice["Laid"]
            and "a cited check" in alice["Laid"] and "Sutherland" not in pages
            and "checked alice's the export" in bob["Human"] and TOY in bob["Human"]
            and "a disputed answer" in dave["Human"] and "mismatch" in dave["Human"]
            and "a disputed answer" in alice["Laid"]
            and "a brought file" in erin["Brought"] and "a brought file" not in erin["Human"]
            and status["the export"] == "stone" and status["a tested answer"] == "checked by its maker"
            and status["a disputed answer"] == "disputed" and status["a brought file"] == "brought in")


def t7(box):
    where = "shelves/%s/items/answer.json" % TOY
    obj = item(TOY, "answer", "a" * 64, "an answer", "alice")
    return (box.refuses(where, obj, b"\n") and box.refuses(where, obj, b" ")
            and box.refuses("shelves/%s/shelf.json" % TOY, shelf(TOY, TOY), b"\n"))


def t8(box):
    where = "shelves/%s/items/%%s.json" % TOY
    clash = []
    for a, b in (("Frank", "frank"), ("é", "ø")):
        root, _ = box.new()
        put(root, where % "one", item(TOY, "answer", "3" * 64, "one", a))
        put(root, where % "two", item(TOY, "answer", "4" * 64, "two", b))
        try:
            C.build(root)
            clash.append(False)
        except C.CatalogError:
            clash.append(True)
    root, _ = box.new()
    put(root, where % "one", item(TOY, "answer", "3" * 64, "one", "gina"))
    C.build(root)
    had = os.path.exists(os.path.join(root, "cairns", "gina.md"))
    os.remove(os.path.join(root, "shelves", TOY, "items", "one.json"))
    put_bytes(root, "cairns/notes-by-hand.md", b"mine\n")
    C.build(root)
    return (all(clash) and had and not os.path.exists(os.path.join(root, "cairns", "gina.md"))
            and os.path.exists(os.path.join(root, "cairns", "notes-by-hand.md")))


def t9(box):
    root, p = box.new()
    same = "5" * 64
    put(root, "shelves/%s/items/s.json" % TOY, item(TOY, "answer", same, "shared bytes", "alice",
        checks=[chk("bob", "second tool")]))
    put(root, "shelves/%s/items/s.json" % OTHER, item(OTHER, "answer", same, "shared bytes", "carol"))
    shelves, items = C.load(root)
    return "checked alice's shared bytes" in C.cairns(items, shelves)["bob"]


def t10(box):
    def load(name):
        with open(os.path.join(REPO, "schema", name), encoding="utf-8") as f:
            return json.load(f)
    s, m = load("shelf.json"), load("manifest.json")
    return (set(s["required"]) == set(C.SHELF_REQUIRED) and set(m["required"]) == set(C.ITEM_REQUIRED)
            and set(m["properties"]) == set(C.ITEM_REQUIRED) | set(C.ITEM_OPTIONAL)
            and set(m["properties"]["level"]["enum"]) == set(C.LEVELS)
            and set(m["$defs"]["check"]["properties"]["method"]["enum"]) == set(C.METHODS))


def t11(box):
    """Codex's control: duplicate Bob's matching check on Alice's item, changing nothing."""
    where = "shelves/%s/items/answer.json" % TOY
    once = chk("bob", "second tool")

    def stones(checks):
        root, _ = box.new()
        put(root, where, item(TOY, "answer", "a" * 64, "an answer", "alice", checks=checks))
        shelves, items = C.load(root)
        page = sections(C.cairns(items, shelves)["bob"])["Human"]
        return page.count("checked alice's an answer")

    try:
        repeated = stones([once, dict(once)])
    except C.CatalogError:
        repeated = None                           # refused: nothing is earned
    different = stones([once, chk("bob", "written test")])
    return repeated in (None, 1) and different == 2


def t12(box):
    """Codex's control: MANIFEST.json holding only an empty files object, claimed by its own digest."""
    for number, manifest in enumerate((b'{"files":{}}', b'{"files":{},"format":"pcs-index/1"}')):
        root, _ = box.new()
        mp = put_bytes(root, "hollow/MANIFEST.json", manifest)
        put(root, "shelves/%s/items/hollow.json" % TOY, item(TOY, "index", mp, "a hollow index", "alice",
            locations=[{"path": "hollow"}]))
        _, text = checked(root)
        if "OK       %s" % mp[:12] in text:
            return False
    return True


def t13(box):
    """Codex's second-round control: a MANIFEST.json that names exactly the format's tables, but
    as a list, or with entries that are not {bytes, sha256}, is CORRUPT; it must not abort the
    run, and the good item after it is still reported."""
    names = list(IR.FILES)
    cases = (
        ("a list of the table names", {"format": IR.FORMAT, "files": names}, False),
        ("entries without bytes", {"format": IR.FORMAT, "files": {n: {"sha256": "0" * 64} for n in names}}, True),
        ("entries that are not objects", {"format": IR.FORMAT, "files": {n: 5 for n in names}}, True),
        ("a size that is not a number", {"format": IR.FORMAT,
                                         "files": {n: {"bytes": "0", "sha256": "0" * 64} for n in names}}, True),
    )
    for label, record, present in cases:
        root, made = box.new()
        data = json.dumps(record, sort_keys=True, separators=(",", ":")).encode("utf-8")
        mp = put_bytes(root, "hollow/MANIFEST.json", data)
        if present:
            for n in names:
                put_bytes(root, "hollow/" + n, b"")
        put(root, "shelves/%s/items/aaa-hollow.json" % TOY, item(TOY, "index", mp, "a hollow index", "alice",
            locations=[{"path": "hollow"}]))
        try:
            _, text = checked(root)
        except Exception as e:
            print("      %s: the check stopped with %s" % (label, type(e).__name__))
            return False
        if "CORRUPT  %s" % mp[:12] not in text or "OK       %s" % made["export"][:12] not in text:
            print("      %s: not reported as CORRUPT followed by the good item: %r" % (label, text))
            return False
    return True


ONLY = "listed by name only: no export, no fingerprint, no check"
COMMIT = "0123456789abcdef0123456789abcdef01234567"


def commit_shelf(slug, commit):
    s = shelf(slug, slug)
    s["source"] = {"commit": commit} if commit else {"repo": "https://example.org/x"}
    return s


def t14(box):
    good = "lib-names@0123456789ab"
    root, _ = box.new()
    put(root, "shelves/%s/shelf.json" % good, commit_shelf(good, COMMIT))
    C.load(root)
    where = "shelves/%s/shelf.json" % good
    return (box.refuses(where, commit_shelf(good, None)) and box.refuses(where, commit_shelf(good, "f" * 40))
            and box.refuses("shelves/lib-names@0123/shelf.json", commit_shelf("lib-names@0123", COMMIT))
            and box.refuses("shelves/lib-names@main/shelf.json", commit_shelf("lib-names@main", COMMIT)))


def names_item(**changes):
    payload = hashlib.sha256(b"the list").hexdigest()
    it = item(TOY, "names", payload, "Lib.A: " + ONLY, "alice", context=ONLY + ". synthetic", origin="external",
              locations=[{"path": "payloads/names.gz"}])
    it.update(changes)
    return {k: v for k, v in it.items() if v is not None or k in ("size_bytes", "run")}


def t15(box):
    where = "shelves/%s/items/names.json" % TOY
    for bad in (names_item(context="a list"), names_item(checks=[chk("bob", "second tool")]),
                names_item(level="CITED", checks=[chk("bob", "reported")]), names_item(level="VOID"),
                names_item(origin=None)):
        if not box.refuses(where, bad):
            return False
    root, _ = box.new()
    put_bytes(root, "payloads/names.gz", b"the list")
    put(root, where, names_item())
    cat = C.build(root)
    with open(os.path.join(root, "CATALOG.md"), encoding="utf-8") as f:
        row = next(x for x in f.read().split("\n") if "Lib.A: " in x)
    with open(os.path.join(root, "cairns", "alice.md"), encoding="utf-8") as f:
        page = sections(f.read())
    _, text = checked(root)
    return (cat is not None and "| none (list file `%s`) |" % names_item()["payload"][:12] in row
            and "brought in" in row and "Lib.A: " in page["Brought"] and "Lib.A: " not in page["Laid"])


def t16(box):
    def load(name):
        with open(os.path.join(REPO, "schema", name), encoding="utf-8") as f:
            return json.load(f)
    s, m = load("shelf.json"), load("manifest.json")
    return (set(m["properties"]["item_kind"]["enum"]) == set(C.ITEM_KINDS)
            and s["properties"]["slug"]["pattern"] == C.SLUG.pattern)


def main():
    tests = [t1, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11, t12, t13, t14, t15, t16]
    box = Box()
    ok = True
    try:
        for k, test in enumerate(tests, 1):
            try:
                good = test(box)
                note = ""
            except Exception as e:                  # a crash is a failure, not the end of the run
                good, note = False, "  (%s: %s)" % (type(e).__name__, str(e)[:120])
            print("%s  %d%s" % ("PASS" if good else "FAIL", k, note))
            ok = ok and good
    finally:
        shutil.rmtree(box.tmp)
    print("OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
