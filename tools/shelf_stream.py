#!/usr/bin/env python3
"""Proof-Cairn-Shelf stage 3: the shelf at full size.

Adds, on top of tools/shelf.py (which is not changed):

  * PackedStore: the same content-addressed store, but each object is kept
    zlib-compressed on disk. An object's name is still the SHA-256 of its
    UNcompressed bytes, and every read is decompressed and re-checked.
  * ingest: one pass over a (possibly .zst-compressed) export that cuts it into
    fingerprinted pages, writes the page table, and reports the SHA-256 of the
    whole uncompressed payload, its byte count and its line count, so the page
    table can be tied to a published hash.
  * run_batch: runs several questions that share one tool and one input in a
    SINGLE pass. The tool reads the input's pages from the store itself instead
    of getting a temporary copy (a 61 GB copy is not practical). Each question
    still gets its own run record and answer.
  * commit / verify_commit: salted commitments for blind replication. A plain
    hash of a small answer ("UNOPENED") can be guessed by hashing both
    possibilities; a random salt stops that.

    python -I tools/shelf_stream.py --store D:/rh-shelf ingest --source solution.ndjson.zst
    python -I tools/shelf_stream.py --store D:/rh-shelf ask --spec questions/stage3-rh.json --pages HASH
    python -I tools/shelf_stream.py --store D:/rh-shelf run-batch Q1 Q2 ... --contributor X --machine Y
    python -I tools/shelf_stream.py --store D:/rh-shelf check-receipts ANSWER --contributor X
    python -I tools/shelf_stream.py commit VALUE_HASH
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
import uuid
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import shelf as S  # noqa: E402

VERSION = "shelf_stream stage3"
LEAN_STREAM = os.path.join(HERE, "lean_stream.py")
COMMIT_TAG = "proof-cairn-shelf commitment v1"


# ------------------------------------------------------------ packed store

class PackedStore(S.Store):
    """Objects stored zlib-compressed; addressed and checked by the SHA-256 of
    the uncompressed bytes. A folder is either packed (has a PACKED marker)
    or plain, never both."""

    def __init__(self, root, level=1):
        marker = os.path.join(root, "PACKED")
        objs = os.path.join(root, "objects")
        if os.path.isdir(objs) and os.listdir(objs) and not os.path.exists(marker):
            raise S.ShelfError("%s is a plain shelf; open it with Store" % root)
        super().__init__(root)
        if not os.path.exists(marker):
            S.write_bytes(marker, b"zlib\n")
        self.level = level
        self._ok = set()          # objects already verified in this process
        self._log = os.path.join(root, "RECORDS")

    def put_record(self, rec):
        h = super().put_record(rec)
        with open(self._log, "ab") as f:
            f.write(h.encode("ascii") + b"\n")
        return h

    def records(self):
        """Only the logged records; pages are never parsed as records."""
        if not os.path.exists(self._log):
            return
        seen = set()
        for line in S.read_bytes(self._log).decode("ascii").split():
            if line in seen:
                continue
            seen.add(line)
            try:
                rec = S.parse_canon(self.get(line))
                S.validate(rec)
                yield line, rec
            except S.ShelfError:
                continue

    def _load(self, p):
        try:
            return zlib.decompress(S.read_bytes(p))
        except zlib.error:
            return None

    def put(self, b: bytes) -> str:
        h = S.sha256(b)
        p = self._path(h)
        if os.path.exists(p):
            if self._load(p) == b:
                return h
            raise S.Conflict("address %s already holds different bytes; refusing to overwrite" % h)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        tmp = "%s.tmp-%s" % (p, uuid.uuid4().hex)
        S.write_bytes(tmp, zlib.compress(b, self.level))
        os.replace(tmp, p)
        return h

    def status(self, h):
        if h in self._ok:
            return "OK" if os.path.exists(self._path(h)) else "MISSING"
        p = self._path(h)
        if not os.path.exists(p):
            return "MISSING"
        b = self._load(p)
        if b is not None and S.sha256(b) == h:
            self._ok.add(h)
            return "OK"
        return "CORRUPT"

    def get(self, h):
        p = self._path(h)
        if not os.path.exists(p):
            raise S.Missing(h)
        b = self._load(p)
        if b is None or S.sha256(b) != h:
            raise S.Corrupt(h)
        return b


def open_store(root):
    return PackedStore(root) if os.path.exists(os.path.join(root, "PACKED")) else S.Store(root)


# ------------------------------------------------------------------ ingest

class _Source:
    """Uncompressed byte stream from a plain file, a .zst file (zstandard
    module if installed, else the zstd command), or '-' for stdin."""

    def __init__(self, path):
        self.proc = None
        self.how = "plain"
        if path == "-":
            self.f = sys.stdin.buffer
        elif path.endswith(".zst"):
            try:
                import zstandard
                self.f = zstandard.ZstdDecompressor(max_window_size=2 ** 31).stream_reader(
                    open(path, "rb"), read_size=1 << 22)
                self.how = "zstandard module"
            except ImportError:
                self.proc = subprocess.Popen(["zstd", "-dc", "--long=31", path],
                                             stdout=subprocess.PIPE, bufsize=1 << 22)
                self.f = self.proc.stdout
                self.how = "zstd command"
        else:
            self.f = open(path, "rb")

    def read_exact(self, n):
        parts, got = [], 0
        while got < n:
            b = self.f.read(n - got)
            if not b:
                break
            parts.append(b)
            got += len(b)
        return b"".join(parts)

    def close(self):
        if self.proc:
            self.f.close()
            if self.proc.wait() != 0:
                raise S.ShelfError("zstd exited with an error")


def ingest(store, source, page_size=4 << 20, contributor="unknown", note="", progress=False):
    """One pass: pages + page table + whole-payload SHA-256 + counts + manifest."""
    t0 = time.time()
    src = _Source(source)
    whole, total, lines, pages = hashlib.sha256(), 0, 0, []
    while True:
        page = src.read_exact(page_size)
        if not page:
            break
        whole.update(page)
        total += len(page)
        lines += page.count(b"\n")
        pages.append(store.put(page))
        if progress and len(pages) % 256 == 0:
            sys.stderr.write("  %d pages, %.1f GB, %.0f s\n" % (len(pages), total / 1e9, time.time() - t0))
    src.close()
    table = store.put_record({"schema": 1, "kind": "pages", "page_size": page_size,
                              "length": total, "pages": pages})
    digest = whole.hexdigest()
    manifest = store.put_record({
        "schema": 1, "kind": "manifest", "payload": table,
        "media_type": "application/x-ndjson; lean4export", "contributor": contributor,
        "date_utc": S.today_utc(),
        "source_context": "ingested from %s (%s); uncompressed sha256 %s; %d bytes; %d lines; %s" % (
            os.path.basename(source), src.how, digest, total, lines, note),
        "producing_run": None, "inputs": []})
    return {"page_table": table, "manifest": manifest, "sha256": digest, "bytes": total,
            "lines": lines, "pages": len(pages), "page_size": page_size,
            "seconds": round(time.time() - t0, 1), "reader": src.how}


# ------------------------------------------------------------ questions

def stage3_context(source_revision):
    return {"source_revision": source_revision, "tool_version": "lean_stream stage3",
            "lean_version": "lean4export 3.1.0 export (Lean not run by the shelf)"}


def make_questions(store, tool_hash, pages_hash, spec, source_revision):
    """spec: list of {"op","params","answer_kind","expected_rule","controls"}."""
    out = []
    for q in spec:
        out.append(S.make_question(store, tool_hash, q["op"], [("export", pages_hash)],
                                   q.get("params", {}), q["answer_kind"], q["expected_rule"],
                                   q.get("controls", []), context=stage3_context(source_revision)))
    return out


# --------------------------------------------------------------- batches

def run_batch(store, question_hashes, contributor, machine_label, trusted_tools=(),
              python=sys.executable, timeout=None):
    """Answer several questions with ONE pass of one tool over one input."""
    qs = [store.get_record(h) for h in question_hashes]
    tools = {q["tool"] for q in qs}
    inputs = {tuple(e["piece"] for e in q["inputs"]) for q in qs}
    if len(tools) != 1 or len(inputs) != 1 or len(next(iter(inputs))) != 1:
        raise S.ShelfError("a batch needs one tool and one input shared by every question")
    tool = next(iter(tools))
    pages_hash = next(iter(inputs))[0]
    trusted = set(trusted_tools) | {S.sha256(S.read_bytes(LEAN_STREAM))}
    if tool not in trusted:
        raise S.ShelfError("tool %s is not trusted here; refusing to execute it" % tool)
    items, index = [], {}

    def item(op, params):
        key = S.canon({"op": op, "params": params})
        if key not in index:
            index[key] = len(items)
            items.append({"op": op, "params": params})
        return index[key]

    plan = []
    for qh, q in zip(question_hashes, qs):
        main = item(q["operation"], q["params"])
        ctl = [(c, item(q["operation"], c["params"]) if c["type"] == "invoke" else None)
               for c in q["controls"]]
        plan.append((qh, q, main, ctl))

    batch_id = str(uuid.uuid4())
    t0 = time.time()
    with tempfile.TemporaryDirectory(prefix="shelf-batch-") as td:
        tp = os.path.join(td, "tool.py")
        S.write_bytes(tp, store.get(tool))
        bp, op_, sp = (os.path.join(td, n) for n in ("batch.json", "out.json", "stats.json"))
        S.write_bytes(bp, S.canon(items))
        argv = [python, "-I", tp, "--store", os.path.abspath(store.root), "--pages", pages_hash,
                "--batch", bp, "--out", op_, "--stats", sp]
        cp = subprocess.run(argv, cwd=td, capture_output=True, timeout=timeout)
        outs, stats, err = None, {}, ""
        if cp.returncode == 0:
            try:
                outs = S.parse_canon(S.read_bytes(op_))
                stats = json.loads(S.read_bytes(sp).decode("utf-8"))
            except (OSError, S.ShelfError, ValueError) as e:
                err = "bad output: %s" % e
        else:
            err = "exit %d: %s" % (cp.returncode, cp.stderr.decode("utf-8", "replace").strip()[-400:])
    seconds = round(time.time() - t0, 1)
    note = "batch %s: %d questions, %d tool items, one pass, %.1f s" % (
        batch_id, len(qs), len(items), seconds)
    runs = []
    for qh, q, main, ctl in plan:
        rec = {"schema": 1, "kind": "run", "occurrence": str(uuid.uuid4()), "question": qh,
               "tool": tool, "inputs": [{"role": e["role"], "position": e["position"],
                                         "piece": e["piece"], "source": None} for e in q["inputs"]],
               "outputs": [], "contributor": contributor, "machine": S.machine_info(machine_label),
               "date_utc": S.today_utc(), "context": q["context"], "status": "completed",
               "controls": [], "note": note}
        if outs is None:
            rec["status"], rec["note"] = "interrupted", note + "; interrupted: " + err
            runs.append(store.put_record(rec))
            continue
        out = outs[main]
        controls = []
        for c, ci in ctl:
            if c["type"] == "contains":
                actual = c["expect"] in out["value"]
                passed = actual
            elif c["type"] == "excludes":
                actual = c["expect"] not in out["value"]
                passed = actual
            else:
                co = outs[ci]
                actual = {"value": co["value"]}
                if "receipts" in co and isinstance(c["expect"], dict) and "offsets" in c["expect"]:
                    actual["offsets"] = [r["offset"] for r in co["receipts"]]
                passed = S.canon(actual) == S.canon(c["expect"])
            controls.append({"name": c["name"], "type": c["type"], "expect": c["expect"],
                             "actual": actual, "passed": bool(passed)})
        rec["controls"] = controls
        ah = store.put_record({"schema": 1, "kind": "answer", "question": qh,
                               "result": out["value"], "receipts": out.get("receipts", [])})
        vh = store.put(S.canon(out["value"]))
        rec["outputs"] = [{"role": "answer", "position": 0, "piece": ah},
                          {"role": "value", "position": 1, "piece": vh}]
        runs.append(store.put_record(rec))
    return {"runs": runs, "stats": stats, "seconds": seconds, "batch": batch_id}


# ------------------------------------------------------------ commitments

def commit(value_hash, salt=None):
    """Return (commitment, salt). Publish the commitment; keep the salt private
    until the reveal."""
    if not S.HEX64.match(value_hash):
        raise S.ShelfError("commit to a sha256 value hash")
    salt = salt or os.urandom(16).hex()
    msg = "%s\n%s\n%s\n" % (COMMIT_TAG, salt, value_hash)
    return hashlib.sha256(msg.encode("ascii")).hexdigest(), salt


def verify_commit(commitment, salt, value_hash):
    return commit(value_hash, salt)[0] == commitment


# --------------------------------------------------------------------- CLI

def main(argv=None):
    ap = argparse.ArgumentParser(prog="shelf_stream", description="Proof-Cairn-Shelf stage 3")
    ap.add_argument("--store", default="_shelf3")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("ingest")
    p.add_argument("--source", required=True)
    p.add_argument("--page-size", type=int, default=4 << 20)
    p.add_argument("--contributor", default="unknown")
    p.add_argument("--plain", action="store_true", help="plain (uncompressed) store")
    p = sub.add_parser("ask", help="create questions from a spec file")
    p.add_argument("--spec", required=True)
    p.add_argument("--pages", required=True)
    p.add_argument("--source-revision", required=True)
    p = sub.add_parser("run-batch")
    p.add_argument("questions", nargs="+")
    p.add_argument("--contributor", required=True)
    p.add_argument("--machine", required=True)
    p.add_argument("--trust-tool", action="append", default=[])
    p = sub.add_parser("check-receipts")
    p.add_argument("answer")
    p.add_argument("--contributor", required=True)
    sub.add_parser("status")
    p = sub.add_parser("commit")
    p.add_argument("value_hash")
    p = sub.add_parser("verify-commit")
    p.add_argument("commitment")
    p.add_argument("salt")
    p.add_argument("value_hash")
    a = ap.parse_args(argv)

    def show(x):
        sys.stdout.write(json.dumps(x, indent=2, sort_keys=True, ensure_ascii=False) + "\n")

    if a.cmd == "commit":
        c, salt = commit(a.value_hash)
        show({"commitment": c, "salt_keep_private_until_reveal": salt})
        return 0
    if a.cmd == "verify-commit":
        ok = verify_commit(a.commitment, a.salt, a.value_hash)
        show({"verified": ok})
        return 0 if ok else 1
    if a.cmd == "ingest":
        st = S.Store(a.store) if a.plain else PackedStore(a.store)
        show(ingest(st, a.source, a.page_size, a.contributor, progress=True))
        return 0
    st = open_store(a.store)
    if a.cmd == "ask":
        spec = json.loads(S.read_bytes(a.spec).decode("utf-8"))
        tool = st.put(S.read_bytes(LEAN_STREAM))
        qs = make_questions(st, tool, a.pages, spec["questions"], a.source_revision)
        show({"tool": tool, "questions": qs})
    elif a.cmd == "run-batch":
        show(run_batch(st, a.questions, a.contributor, a.machine, a.trust_tool))
    elif a.cmd == "check-receipts":
        import path_check
        show(st.get_record(path_check.check_answer(st, a.answer, a.contributor)))
    elif a.cmd == "status":
        show(S.derive_status(st))
    return 0


if __name__ == "__main__":
    sys.exit(main())
