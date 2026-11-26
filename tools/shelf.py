#!/usr/bin/env python3
"""Proof Shelf: local MVP, stage 1.

One storage primitive: immutable bytes stored under their SHA-256.
Everything else (questions, answers, runs, checks, page tables) is a
canonical-JSON record stored the same way.

Standard library only. See MVP.md (spec, with revision notes) and
FRAMEWORK.md (the design). Run the acceptance tests with:

    python -I tests/run_all.py
"""
import argparse
import datetime
import hashlib
import json
import os
import platform
import re
import subprocess
import sys
import tempfile
import time
import uuid

VERSION = "proof-shelf-mvp stage1"
HEX64 = re.compile(r"^[0-9a-f]{64}$")
UUID_RE = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
OPS_PATH = os.path.join(HERE, "shelf_ops.py")
FIXTURES = os.path.join(REPO, "fixtures", "mvp")


# ---------------------------------------------------------------- errors

class ShelfError(Exception):
    pass


class Conflict(ShelfError):
    """Different bytes offered at an address that already holds bytes."""


class Missing(ShelfError):
    pass


class Corrupt(ShelfError):
    pass


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def today_utc() -> str:
    return datetime.datetime.now(datetime.timezone.utc).date().isoformat()


# ---------------------------------------------------------- canonical JSON

def _check_values(x, path="$"):
    if x is None or isinstance(x, (bool, str)):
        return
    if isinstance(x, int):
        return
    if isinstance(x, float):
        raise ShelfError("float not allowed at %s (integers only)" % path)
    if isinstance(x, list):
        for i, v in enumerate(x):
            _check_values(v, "%s[%d]" % (path, i))
        return
    if isinstance(x, dict):
        for k, v in x.items():
            if not isinstance(k, str):
                raise ShelfError("non-string key at %s" % path)
            _check_values(v, "%s.%s" % (path, k))
        return
    raise ShelfError("unsupported type %s at %s" % (type(x).__name__, path))


def canon(obj) -> bytes:
    """The one canonical form: UTF-8, sorted keys, compact, no BOM, no
    trailing newline, integers only. Always bytes, never text-mode writes."""
    _check_values(obj)
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def _no_dupes(pairs):
    d = {}
    for k, v in pairs:
        if k in d:
            raise ShelfError("duplicate key %r" % k)
        d[k] = v
    return d


def _bad_float(s):
    raise ShelfError("float %s not allowed" % s)


def _bad_const(s):
    raise ShelfError("constant %s not allowed" % s)


def parse_canon(b: bytes):
    """Parse bytes that must already be in canonical form."""
    if b.startswith(b"\xef\xbb\xbf"):
        raise ShelfError("BOM not allowed")
    try:
        obj = json.loads(b.decode("utf-8"), object_pairs_hook=_no_dupes,
                         parse_float=_bad_float, parse_constant=_bad_const)
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        raise ShelfError("not JSON: %s" % e)
    if canon(obj) != b:
        raise ShelfError("JSON is not in canonical form")
    return obj


def write_bytes(path: str, b: bytes):
    with open(path, "wb") as f:
        f.write(b)


def read_bytes(path: str) -> bytes:
    with open(path, "rb") as f:
        return f.read()


# ------------------------------------------------------------------ store

class Store:
    """A local folder of content-addressed objects: objects/ab/cdef..."""

    def __init__(self, root: str):
        self.root = root
        os.makedirs(os.path.join(root, "objects"), exist_ok=True)

    def _path(self, h: str) -> str:
        if not HEX64.match(h):
            raise ShelfError("not a sha256 address: %r" % h)
        return os.path.join(self.root, "objects", h[:2], h[2:])

    def put(self, b: bytes) -> str:
        """Preserve: idempotent; never overwrites different bytes."""
        h = sha256(b)
        p = self._path(h)
        if os.path.exists(p):
            old = read_bytes(p)
            if old == b:
                return h
            raise Conflict("address %s already holds different bytes "
                           "(existing copy is corrupt); refusing to overwrite" % h)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        tmp = "%s.tmp-%s" % (p, uuid.uuid4().hex)
        write_bytes(tmp, b)
        os.replace(tmp, p)
        return h

    def status(self, h: str) -> str:
        p = self._path(h)
        if not os.path.exists(p):
            return "MISSING"
        return "OK" if sha256(read_bytes(p)) == h else "CORRUPT"

    def get(self, h: str) -> bytes:
        """Retrieve: exact bytes, or Missing / Corrupt."""
        p = self._path(h)
        if not os.path.exists(p):
            raise Missing(h)
        b = read_bytes(p)
        if sha256(b) != h:
            raise Corrupt(h)
        return b

    def put_record(self, rec: dict) -> str:
        validate(rec)
        return self.put(canon(rec))

    def get_record(self, h: str) -> dict:
        rec = parse_canon(self.get(h))
        validate(rec)
        return rec

    def hashes(self):
        base = os.path.join(self.root, "objects")
        for d in sorted(os.listdir(base)):
            for f in sorted(os.listdir(os.path.join(base, d))):
                if ".tmp-" not in f:
                    yield d + f

    def records(self):
        """(hash, record) for every valid record object; raw payloads skipped."""
        for h in self.hashes():
            try:
                b = self.get(h)
                rec = parse_canon(b)
                if isinstance(rec, dict) and rec.get("schema") == 1 and "kind" in rec:
                    validate(rec)
                    yield h, rec
            except ShelfError:
                continue


# ------------------------------------------------------ record validation

CONTEXT_KEYS = {"source_revision", "tool_version", "lean_version"}
MACHINE_KEYS = {"label", "os", "python"}

SCHEMAS = {
    "pages": {"page_size": "posint", "length": "nonneg", "pages": "reflist"},
    "manifest": {"payload": "ref", "media_type": "str", "contributor": "str",
                 "date_utc": "date", "source_context": "str",
                 "producing_run": "ref?", "inputs": "io_in"},
    "question": {"operation": "str", "command": "str", "params": "obj",
                 "inputs": "q_in", "tool": "ref",
                 "answer_kind": ("receipt", "absence", "mixed", "derived"),
                 "expected_rule": "str", "controls": "controls",
                 "context": "context"},
    "answer": {"question": "ref", "result": "any", "receipts": "list"},
    "run": {"occurrence": "uuid", "question": "ref", "tool": "ref",
            "inputs": "io_in", "outputs": "io_out", "contributor": "str",
            "machine": "machine", "date_utc": "date", "context": "context",
            "status": ("completed", "interrupted"), "controls": "list",
            "note": "str"},
    "check": {"occurrence": "uuid", "targets": "reflist", "checker": "str",
              "contributor": "str", "date_utc": "date",
              "method": ("point", "completeness", "integrity", "compare"),
              "scope": "str", "outcome": ("accept", "reject", "blocked"),
              "evidence": "reflist", "context": "context", "reads": "obj",
              "details": "list"},
}


def _is_ref(x):
    return isinstance(x, str) and bool(HEX64.match(x))


def _positions_ok(entries):
    return [e.get("position") for e in entries] == list(range(len(entries)))


def _check_field(kind, name, typ, v):
    bad = ShelfError("%s.%s: bad value %r (expected %s)" % (kind, name, v, typ))
    if isinstance(typ, tuple):
        if v not in typ:
            raise bad
    elif typ == "ref":
        if not _is_ref(v):
            raise bad
    elif typ == "ref?":
        if v is not None and not _is_ref(v):
            raise bad
    elif typ == "str":
        if not isinstance(v, str):
            raise bad
    elif typ in ("posint", "nonneg"):
        if not isinstance(v, int) or isinstance(v, bool) or v < (1 if typ == "posint" else 0):
            raise bad
    elif typ == "date":
        if not isinstance(v, str) or not DATE_RE.match(v):
            raise bad
    elif typ == "uuid":
        if not isinstance(v, str) or not UUID_RE.match(v):
            raise bad
    elif typ == "obj":
        if not isinstance(v, dict):
            raise bad
    elif typ == "list":
        if not isinstance(v, list):
            raise bad
    elif typ == "any":
        pass
    elif typ == "reflist":
        if not isinstance(v, list) or not all(_is_ref(x) for x in v):
            raise bad
    elif typ in ("q_in", "io_in", "io_out"):
        keys = {"q_in": {"role", "position", "piece"},
                "io_out": {"role", "position", "piece"},
                "io_in": {"role", "position", "piece", "source"}}[typ]
        if not isinstance(v, list):
            raise bad
        for e in v:
            if not isinstance(e, dict) or set(e) != keys:
                raise bad
            if not isinstance(e["role"], str) or not _is_ref(e["piece"]):
                raise bad
            if typ == "io_in" and e["source"] is not None:
                s = e["source"]
                if (not isinstance(s, dict) or set(s) != {"run", "role", "position"}
                        or not _is_ref(s["run"]) or not isinstance(s["role"], str)
                        or not isinstance(s["position"], int)):
                    raise bad
        if not _positions_ok(v):
            raise ShelfError("%s.%s: positions must be 0,1,2,... in order" % (kind, name))
    elif typ == "context":
        if not isinstance(v, dict) or set(v) != CONTEXT_KEYS or \
                not all(isinstance(v[k], str) for k in CONTEXT_KEYS):
            raise bad
    elif typ == "machine":
        if not isinstance(v, dict) or set(v) != MACHINE_KEYS or \
                not all(isinstance(v[k], str) for k in MACHINE_KEYS):
            raise bad
    elif typ == "controls":
        if not isinstance(v, list):
            raise bad
        for c in v:
            if not isinstance(c, dict) or set(c) != {"name", "type", "params", "expect"}:
                raise bad
            if c["type"] not in ("invoke", "contains", "excludes"):
                raise bad
    else:
        raise ShelfError("unknown field type %s" % typ)


def validate(rec):
    """Relate: strict schema check. Unknown or missing fields are errors."""
    if not isinstance(rec, dict):
        raise ShelfError("record must be a JSON object")
    kind = rec.get("kind")
    if rec.get("schema") != 1 or kind not in SCHEMAS:
        raise ShelfError("record needs schema 1 and a known kind, got %r" % kind)
    fields = SCHEMAS[kind]
    want = set(fields) | {"schema", "kind"}
    if set(rec) != want:
        raise ShelfError("%s: fields %s missing, %s unexpected" % (
            kind, sorted(want - set(rec)), sorted(set(rec) - want)))
    for name, typ in fields.items():
        _check_field(kind, name, typ, rec[name])
    _check_values(rec)
    return True


def refs(rec) -> list:
    """Every address a record points at, by field (not by guessing)."""
    k = rec["kind"]
    out = []
    if k == "pages":
        out += rec["pages"]
    elif k == "manifest":
        out.append(rec["payload"])
        if rec["producing_run"]:
            out.append(rec["producing_run"])
        out += [e["piece"] for e in rec["inputs"]]
    elif k == "question":
        out.append(rec["tool"])
        out += [e["piece"] for e in rec["inputs"]]
    elif k == "answer":
        out.append(rec["question"])
    elif k == "run":
        out += [rec["question"], rec["tool"]]
        for e in rec["inputs"]:
            out.append(e["piece"])
            if e["source"]:
                out.append(e["source"]["run"])
        out += [e["piece"] for e in rec["outputs"]]
    elif k == "check":
        out += rec["targets"] + rec["evidence"]
    return out


# ------------------------------------------------- page fingerprints (pages)

def put_paged(store: Store, data: bytes, page_size: int) -> str:
    """Store bytes as fixed-size pages plus a page table. The table's hash is
    the identity of the whole payload: it commits to every page's hash, so a
    checker can verify any one page without reading the others."""
    pages = [store.put(data[i:i + page_size]) for i in range(0, len(data), page_size)]
    return store.put_record({"schema": 1, "kind": "pages", "page_size": page_size,
                             "length": len(data), "pages": pages})


def _as_pages(store: Store, h: str):
    try:
        rec = parse_canon(store.get(h))
    except ShelfError:
        return None
    if isinstance(rec, dict) and rec.get("kind") == "pages" and rec.get("schema") == 1:
        validate(rec)
        return rec
    return None


def read_range(store: Store, pages_hash: str, offset: int, length: int, reads=None) -> bytes:
    """Read bytes [offset, offset+length) touching only the pages that hold
    them. Every page read is verified against its hash by Store.get.
    `reads` (a set) collects the page indexes actually read."""
    t = _as_pages(store, pages_hash)
    if t is None:
        raise ShelfError("%s is not a page table" % pages_hash)
    if offset < 0 or length < 0 or offset + length > t["length"]:
        raise ShelfError("range outside payload")
    if length == 0:
        return b""
    ps = t["page_size"]
    first, last = offset // ps, (offset + length - 1) // ps
    buf = b"".join(store.get(t["pages"][i]) for i in range(first, last + 1))
    if reads is not None:
        reads.update(range(first, last + 1))
    start = offset - first * ps
    return buf[start:start + length]


def piece_status(store: Store, h: str) -> str:
    """OK / MISSING / CORRUPT for a piece; for a page table, the worst status
    of the table and every page it lists."""
    st = store.status(h)
    if st != "OK":
        return st
    t = _as_pages(store, h)
    if t is None:
        return "OK"
    worst = "OK"
    for p in t["pages"]:
        ps = store.status(p)
        if ps == "CORRUPT":
            return "CORRUPT"
        if ps == "MISSING":
            worst = "MISSING"
    return worst


def resolve_input(store: Store, h: str) -> bytes:
    """Bytes of a piece; a page table resolves to its reassembled payload."""
    t = _as_pages(store, h)
    if t is None:
        return store.get(h)
    data = b"".join(store.get(p) for p in t["pages"])
    if len(data) != t["length"]:
        raise Corrupt("page table %s: length mismatch" % h)
    return data


# --------------------------------------------------------------- questions

def default_context(source_revision="proof-shelf fixtures/mvp v1"):
    return {"source_revision": source_revision, "tool_version": VERSION,
            "lean_version": "not_applicable"}


def make_question(store, tool_hash, operation, inputs, params, answer_kind,
                  expected_rule, controls, context=None):
    """inputs: list of (role, piece_hash), in order; positions are 0,1,2..."""
    q = {
        "schema": 1, "kind": "question", "operation": operation,
        "command": "python -I shelf_ops.py %s PARAMS_JSON OUT INPUT..." % operation,
        "params": params,
        "inputs": [{"role": r, "position": i, "piece": p} for i, (r, p) in enumerate(inputs)],
        "tool": tool_hash, "answer_kind": answer_kind,
        "expected_rule": expected_rule, "controls": controls,
        "context": context or default_context(),
    }
    return store.put_record(q)


def local_tool_hash() -> str:
    return sha256(read_bytes(OPS_PATH))


def put_local_tool(store: Store) -> str:
    return store.put(read_bytes(OPS_PATH))


# ------------------------------------------------------------------ runner

def machine_info(label: str) -> dict:
    return {"label": label, "os": "%s %s" % (platform.system(), platform.release()),
            "python": platform.python_version()}


def _invoke(tool_bytes, op, params, blobs, timeout=120):
    """Run one operation in a fresh, empty folder holding only the tool and
    the declared inputs. Returns (output_object, error_text)."""
    with tempfile.TemporaryDirectory(prefix="shelf-run-") as td:
        tool = os.path.join(td, "shelf_ops.py")
        write_bytes(tool, tool_bytes)
        paths = []
        for i, b in enumerate(blobs):
            p = os.path.join(td, "input_%d" % i)
            write_bytes(p, b)
            paths.append(p)
        out = os.path.join(td, "out.json")
        argv = [sys.executable, "-I", tool, op,
                json.dumps(params, sort_keys=True, separators=(",", ":")), out] + paths
        try:
            cp = subprocess.run(argv, cwd=td, capture_output=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return None, "timeout"
        if cp.returncode != 0:
            return None, "exit %d: %s" % (cp.returncode,
                                           cp.stderr.decode("utf-8", "replace").strip()[-300:])
        try:
            obj = parse_canon(read_bytes(out))
        except (OSError, ShelfError) as e:
            return None, "bad output: %s" % e
        if not isinstance(obj, dict) or "value" not in obj or \
                not set(obj) <= {"value", "receipts"}:
            return None, "bad output shape"
        return obj, None


def _control_actual(out):
    a = {"value": out["value"]}
    if "receipts" in out:
        a["offsets"] = [r["offset"] for r in out["receipts"]]
    return a


def verify_source(store: Store, entry) -> str:
    """OK / UNRESOLVED / MISMATCH for an input's declared source. A source
    is never inferred from matching hashes; only declared links are checked."""
    s = entry["source"]
    if s is None:
        return "NONE"
    if store.status(s["run"]) != "OK":
        return "UNRESOLVED"
    try:
        r = store.get_record(s["run"])
    except ShelfError:
        return "MISMATCH"
    if r["kind"] != "run":
        return "MISMATCH"
    for o in r["outputs"]:
        if o["role"] == s["role"] and o["position"] == s["position"]:
            return "OK" if o["piece"] == entry["piece"] else "MISMATCH"
    return "MISMATCH"


def run_question(store, qhash, contributor, machine_label, trusted_tools=None,
                 sources=None, date_utc=None, note=""):
    """Execute a question once. Returns the run record's hash.
    Tools are executed only if trusted (never automatically after import)."""
    q = store.get_record(qhash)
    if q["kind"] != "question":
        raise ShelfError("%s is not a question" % qhash)
    trusted = set(trusted_tools or ()) | {local_tool_hash()}
    if q["tool"] not in trusted:
        raise ShelfError("tool %s is not trusted here; refusing to execute it" % q["tool"])
    tool_bytes = store.get(q["tool"])
    sources = sources or {}
    inputs = []
    for e in q["inputs"]:
        ent = {"role": e["role"], "position": e["position"], "piece": e["piece"],
               "source": sources.get(e["position"])}
        if ent["source"] is not None and verify_source(store, ent) != "OK":
            raise ShelfError("declared source for input %d does not match the prior "
                             "run's output; rejected" % e["position"])
        inputs.append(ent)
    blobs = [resolve_input(store, e["piece"]) for e in q["inputs"]]

    out, err = _invoke(tool_bytes, q["operation"], q["params"], blobs)
    rec = {"schema": 1, "kind": "run", "occurrence": str(uuid.uuid4()),
           "question": qhash, "tool": q["tool"], "inputs": inputs, "outputs": [],
           "contributor": contributor, "machine": machine_info(machine_label),
           "date_utc": date_utc or today_utc(), "context": q["context"],
           "status": "completed", "controls": [], "note": note}
    if out is None:
        rec["status"] = "interrupted"
        rec["note"] = (note + " " if note else "") + "interrupted: " + err
        return store.put_record(rec)

    controls = []
    for c in q["controls"]:
        if c["type"] == "contains":
            actual = c["expect"] in out["value"]
            passed = actual
        elif c["type"] == "excludes":
            actual = c["expect"] not in out["value"]
            passed = actual
        else:
            cout, cerr = _invoke(tool_bytes, q["operation"], c["params"], blobs)
            actual = _control_actual(cout) if cout is not None else ("error: " + cerr)
            passed = cout is not None and canon(actual) == canon(c["expect"])
        controls.append({"name": c["name"], "type": c["type"], "expect": c["expect"],
                         "actual": actual, "passed": bool(passed)})
    rec["controls"] = controls

    answer = {"schema": 1, "kind": "answer", "question": qhash,
              "result": out["value"], "receipts": out.get("receipts", [])}
    ah = store.put_record(answer)
    vh = store.put(canon(out["value"]))
    rec["outputs"] = [{"role": "answer", "position": 0, "piece": ah},
                      {"role": "value", "position": 1, "piece": vh}]
    return store.put_record(rec)


def output_of(run_rec, role="answer"):
    for o in run_rec["outputs"]:
        if o["role"] == role:
            return o["piece"]
    return None


# ------------------------------------------------------------------ checks

def _check_record(targets, checker, contributor, method, scope, outcome,
                  evidence, context, reads, details):
    return {"schema": 1, "kind": "check", "occurrence": str(uuid.uuid4()),
            "targets": targets, "checker": checker, "contributor": contributor,
            "date_utc": today_utc(), "method": method, "scope": scope,
            "outcome": outcome, "evidence": evidence, "context": context,
            "reads": reads, "details": details}


def check_receipts(store, answer_hash, contributor):
    """Point-check every receipt of a receipt (or mixed) answer, reading only
    the pages that hold each receipt plus the byte just before it (to confirm
    the receipt starts a line). Establishes the reported locations only, not
    completeness."""
    t0 = time.perf_counter()
    a = store.get_record(answer_hash)
    q = store.get_record(a["question"])
    if q["answer_kind"] not in ("receipt", "mixed"):
        raise ShelfError("question is not a receipt question")
    want = q["params"]["target"].encode("utf-8") + b"\n"
    reads, details, evidence = set(), [], []
    ok = True
    for r in a["receipts"]:
        src = q["inputs"][r["input_index"]]["piece"]
        if src not in evidence:
            evidence.append(src)
        start = r["offset"] - 1 if r["offset"] > 0 else 0
        try:
            chunk = read_range(store, src, start, r["length"] + (r["offset"] - start), reads)
        except ShelfError as e:
            ok = False
            details.append({"offset": r["offset"], "ok": False, "why": str(e)})
            continue
        before, line = chunk[:r["offset"] - start], chunk[r["offset"] - start:]
        good = ((r["offset"] == 0 or before == b"\n") and line == want
                and line.count(b"\n") == 1 and sha256(line) == r["line_sha256"])
        ok = ok and good
        details.append({"offset": r["offset"], "ok": good})
    t = _as_pages(store, evidence[0]) if evidence else None
    rd = {"pages_read": len(reads), "pages_total": len(t["pages"]) if t else 0,
          "elapsed_us": int((time.perf_counter() - t0) * 1e6)}
    rec = _check_record([answer_hash], "shelf.check_receipts/" + VERSION, contributor,
                        "point", "reported receipt locations only; not completeness",
                        "accept" if ok else "reject", evidence, q["context"], rd, details)
    return store.put_record(rec)


def check_filter_completeness(store, answer_hash, contributor):
    """Absence half of the S1 filter claim: every even element of D is in E,
    and nothing else is. Written independently of the operation."""
    a = store.get_record(answer_hash)
    q = store.get_record(a["question"])
    d_hash = q["inputs"][0]["piece"]
    d = json.loads(resolve_input(store, d_hash).decode("utf-8"))
    expected = [x for x in d if not (x & 1)]
    ok = a["result"] == expected
    missing = [x for x in expected if x not in a["result"]]
    extra = [x for x in a["result"] if x not in expected]
    rec = _check_record([answer_hash], "shelf.check_filter_completeness/" + VERSION,
                        contributor, "completeness",
                        "E equals the full even subset of D, in D's order",
                        "accept" if ok else "reject", [d_hash], q["context"],
                        {"bytes_read": len(canon(d))},
                        [{"missing": missing, "extra": extra}])
    return store.put_record(rec)


def check_filter_point(store, answer_hash, contributor):
    """Receipt half of the S1 filter claim: each listed element is in D and even."""
    a = store.get_record(answer_hash)
    q = store.get_record(a["question"])
    d_hash = q["inputs"][0]["piece"]
    d = json.loads(resolve_input(store, d_hash).decode("utf-8"))
    bad = [x for x in a["result"] if x not in d or x % 2]
    rec = _check_record([answer_hash], "shelf.check_filter_point/" + VERSION, contributor,
                        "point", "each listed element is in D and even; not completeness",
                        "reject" if bad else "accept", [d_hash], q["context"],
                        {"bytes_read": len(canon(d))}, [{"bad": bad}])
    return store.put_record(rec)


def check_integrity(store, targets, contributor, context=None):
    """Check that targets (and everything a target record points at) are
    present and uncorrupted. A check may target an earlier check (T08)."""
    details, outcome = [], "accept"
    for h in targets:
        st = store.status(h)
        sub = []
        if st == "OK":
            try:
                rec = parse_canon(store.get(h))
                if isinstance(rec, dict) and rec.get("schema") == 1:
                    validate(rec)
                    sub = [(x, piece_status(store, x)) for x in refs(rec)]
            except ShelfError:
                pass
        bad = [x for x, s in sub if s != "OK"]
        details.append({"target": h, "status": st, "unresolved": bad})
        if st == "CORRUPT":
            outcome = "reject"
        elif (st == "MISSING" or bad) and outcome == "accept":
            outcome = "blocked"
    rec = _check_record(list(targets), "shelf.check_integrity/" + VERSION, contributor,
                        "integrity", "presence and hash integrity of targets and their references",
                        outcome, [], context or default_context(), {}, details)
    return store.put_record(rec)


# ----------------------------------------------------------------- compare

def run_eligibility(store, run_hash):
    r = store.get_record(run_hash)
    if r["status"] != "completed":
        return "INTERRUPTED", r
    if any(not c["passed"] for c in r["controls"]):
        return "VOID", r
    for x in refs(r):
        if piece_status(store, x) != "OK":
            return "BLOCKED", r
    for e in r["inputs"]:
        if e["source"] is not None and verify_source(store, e) != "OK":
            return "PROVENANCE-REJECTED", r
    return "ELIGIBLE", r


def compare(store, run_a, run_b):
    """MATCH means the canonical answer bytes agree. It does not establish
    independence or correctness."""
    ea, ra = run_eligibility(store, run_a)
    eb, rb = run_eligibility(store, run_b)
    res = {"eligibility": [ea, eb]}
    if ra["question"] != rb["question"]:
        qa, qb = store.get_record(ra["question"]), store.get_record(rb["question"])
        same_but_context = ({k: v for k, v in qa.items() if k != "context"} ==
                            {k: v for k, v in qb.items() if k != "context"})
        res["verdict"] = "NOT_COMPARABLE"
        res["reason"] = ("context mismatch: not the same experiment" if same_but_context
                         else "different questions")
        return res
    if ra["context"] != rb["context"] or ra["tool"] != rb["tool"]:
        res["verdict"], res["reason"] = "NOT_COMPARABLE", "context or tool mismatch"
        return res
    if ea != "ELIGIBLE" or eb != "ELIGIBLE":
        res["verdict"], res["reason"] = "NOT_ELIGIBLE", "a run is %s/%s" % (ea, eb)
        return res
    same = output_of(ra) == output_of(rb)
    res["verdict"] = "MATCH" if same else "MISMATCH"
    res["independence"] = {
        "same_contributor_claimed": ra["contributor"] == rb["contributor"],
        "same_machine_label_claimed": ra["machine"]["label"] == rb["machine"]["label"],
        "same_os": ra["machine"]["os"] == rb["machine"]["os"],
        "verified": False,
    }
    res["replicated"] = False
    res["reason"] = ("bytes agree; independence is unverified in this MVP, so this is "
                     "not REPLICATED" if same else "answers differ")
    return res


# ------------------------------------------------------------- status view

def derive_status(store):
    """Derive labels from immutable records. Three things stay separate:
    integrity/execution (per run) and the claim label (per answer)."""
    recs = dict(store.records())
    runs = {h: r for h, r in recs.items() if r["kind"] == "run"}
    checks = [r for r in recs.values() if r["kind"] == "check"]
    run_rows = {}
    for h in runs:
        e, r = run_eligibility(store, h)
        run_rows[h] = {"run": h, "question": r["question"], "execution": e,
                       "answer": output_of(r), "contributor": r["contributor"],
                       "machine": r["machine"]["label"]}
    rejected, point_ok, complete_ok = set(), set(), set()
    for c in checks:
        for t in c["targets"]:
            if c["outcome"] == "reject":
                rejected.add(t)
            elif c["outcome"] == "accept" and c["method"] == "point":
                point_ok.add(t)
            elif c["outcome"] == "accept" and c["method"] == "completeness":
                complete_ok.add(t)
    by_q = {}
    for h, row in run_rows.items():
        if row["execution"] == "ELIGIBLE":
            by_q.setdefault(row["question"], {}).setdefault(row["answer"], []).append(h)
    answers = {}
    for qh, groups in by_q.items():
        kind = recs[qh]["answer_kind"] if qh in recs else "?"
        for ah, rs in groups.items():
            notes = []
            if len(groups) > 1:
                claim = "DISPUTED"
                notes.append("eligible runs of this question disagree")
            elif ah in rejected:
                claim = "DISPUTED"
                notes.append("a scoped check rejected this answer")
            elif kind == "receipt" and ah in point_ok:
                claim = "POINT-CHECKED"
            elif kind == "mixed" and ah in point_ok and ah in complete_ok:
                claim = "POINT-CHECKED + COMPLETENESS-CHECKED"
            else:
                claim = "SINGLE-RUN"
                if kind == "mixed" and (ah in point_ok) != (ah in complete_ok):
                    notes.append("mixed claim: only one half checked")
            if len(rs) >= 2 and claim != "DISPUTED":
                notes.append("%d runs match byte for byte; independence unverified, "
                             "so not REPLICATED" % len(rs))
            answers[ah] = {"answer": ah, "question": qh, "kind": kind, "claim": claim,
                           "runs": sorted(rs), "notes": notes, "upstream": "OK"}
    # upstream: follow declared sources only
    for ah, row in answers.items():
        for rh in row["runs"]:
            for e in runs[rh]["inputs"]:
                s = e["source"]
                if s is None:
                    continue
                parent_ans = run_rows.get(s["run"], {}).get("answer")
                parent = answers.get(parent_ans)
                if parent is None:
                    row["upstream"] = "INPUT NOT ELIGIBLE OR UNRESOLVED"
                elif parent["claim"] == "DISPUTED":
                    row["upstream"] = "INPUT DISPUTED"
    return {"runs": list(run_rows.values()), "answers": list(answers.values())}


# ---------------------------------------------------------------- exchange

def exchange(src: Store, dst: Store, hashes, closure=False):
    """Copy objects by hash, verifying each on arrival. Never executes
    anything. With closure=True, follows record references."""
    todo, seen = list(hashes), set()
    res = {"copied": [], "already_present": [], "missing": [], "corrupt": [], "conflict": []}
    while todo:
        h = todo.pop(0)
        if h in seen:
            continue
        seen.add(h)
        st = src.status(h)
        if st != "OK":
            res["missing" if st == "MISSING" else "corrupt"].append(h)
            continue
        b = src.get(h)
        if dst.status(h) == "OK":
            res["already_present"].append(h)
        else:
            try:
                dst.put(b)
                res["copied"].append(h)
            except Conflict:
                res["conflict"].append(h)
                continue
        if closure:
            try:
                rec = parse_canon(b)
                if isinstance(rec, dict) and rec.get("schema") == 1:
                    validate(rec)
                    todo += refs(rec)
            except ShelfError:
                pass
    return res


# ---------------------------------------------------------------- fixtures

def fixture_bytes(name: str) -> bytes:
    """Frozen fixture bytes, checked against FIXTURES.sha256."""
    path = os.path.join(FIXTURES, name)
    if name == "s2-big.txt" and not os.path.exists(path):
        sys.path.insert(0, FIXTURES)
        import make_big  # noqa: E402
        write_bytes(path, make_big.make())
    b = read_bytes(path)
    frozen = {}
    for line in read_bytes(os.path.join(FIXTURES, "FIXTURES.sha256")).decode().splitlines():
        h, n = line.split()
        frozen[n] = h
    if sha256(b) != frozen[name]:
        raise ShelfError("fixture %s does not match its frozen sha256" % name)
    return b


def setup_s2(store, big=False):
    """Put the S2 fixture (as pages) and the tool; make the S2 receipt and
    absence questions. Returns dict of hashes."""
    tool = put_local_tool(store)
    if big:
        text = put_paged(store, fixture_bytes("s2-big.txt"), 4096)
        beta = {"value": {"found": 1}, "offsets": [(777 - 1) * 13]}
    else:
        text = put_paged(store, fixture_bytes("s2.txt"), 8)
        beta = {"value": {"found": 1}, "offsets": [6]}
    receipt_q = make_question(
        store, tool, "find_lines", [("text", text)], {"target": "alpha"}, "receipt",
        "every line exactly equal to 'alpha', with byte offset, length and line sha256",
        [{"name": "positive: beta is found where it is", "type": "invoke",
          "params": {"target": "beta"}, "expect": beta},
         {"name": "negative: delta is not found", "type": "invoke",
          "params": {"target": "delta"}, "expect": {"value": {"found": 0}, "offsets": []}}])
    absence_q = make_question(
        store, tool, "absent_line", [("text", text)], {"target": "delta"}, "absence",
        "'absent' if no line is exactly 'delta'",
        [{"name": "positive: alpha is present", "type": "invoke",
          "params": {"target": "alpha"}, "expect": {"value": "present"}},
         {"name": "negative: zeta is absent", "type": "invoke",
          "params": {"target": "zeta"}, "expect": {"value": "absent"}}])
    return {"tool": tool, "text": text, "receipt_q": receipt_q, "absence_q": absence_q}


def setup_s1(store, buggy=False):
    tool = put_local_tool(store)
    d = store.put(fixture_bytes("D.json"))
    q = make_question(
        store, tool, "filter_even_buggy" if buggy else "filter_even", [("dataset", d)], {},
        "mixed", "E = the even elements of D, in D's order",
        [{"name": "positive: 2 is included", "type": "contains", "params": None, "expect": 2},
         {"name": "negative: 3 is excluded", "type": "excludes", "params": None, "expect": 3}])
    return {"tool": tool, "D": d, "filter_q": q}


def derived_question(store, tool, op, e_hash):
    return make_question(store, tool, op, [("evens", e_hash)], {}, "derived",
                         "%s of E (reads E only)" % op, [])


# --------------------------------------------------------------------- CLI

def _print(obj):
    sys.stdout.write(json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="shelf", description="Proof Shelf local MVP (stage 1)")
    ap.add_argument("--store", default="_shelf", help="shelf folder (default ./_shelf)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("put"); p.add_argument("file"); p.add_argument("--pages", type=int)
    p = sub.add_parser("get"); p.add_argument("hash"); p.add_argument("--out")
    p = sub.add_parser("validate"); p.add_argument("hash", nargs="?")
    p = sub.add_parser("run"); p.add_argument("question")
    p.add_argument("--contributor", required=True); p.add_argument("--machine", required=True)
    p.add_argument("--trust-tool", action="append", default=[])
    p = sub.add_parser("check-receipts"); p.add_argument("answer")
    p.add_argument("--contributor", required=True)
    p = sub.add_parser("compare"); p.add_argument("run_a"); p.add_argument("run_b")
    sub.add_parser("status")
    p = sub.add_parser("exchange"); p.add_argument("--to", required=True)
    p.add_argument("--closure", action="store_true"); p.add_argument("hashes", nargs="+")
    p = sub.add_parser("demo-s2", help="set up S2 and run the absence question once")
    p.add_argument("--contributor", required=True); p.add_argument("--machine", required=True)
    a = ap.parse_args(argv)
    st = Store(a.store)

    if a.cmd == "put":
        b = read_bytes(a.file)
        print(put_paged(st, b, a.pages) if a.pages else st.put(b))
    elif a.cmd == "get":
        try:
            b = st.get(a.hash)
        except Missing:
            print("MISSING"); return 1
        except Corrupt:
            print("CORRUPT"); return 1
        if a.out:
            write_bytes(a.out, b)
        else:
            sys.stdout.buffer.write(b)
    elif a.cmd == "validate":
        hs = [a.hash] if a.hash else list(st.hashes())
        bad = 0
        for h in hs:
            s = st.status(h)
            if s != "OK":
                print(h, s); bad += 1
        print("checked %d objects, %d problems" % (len(hs), bad))
        return 1 if bad else 0
    elif a.cmd == "run":
        print(run_question(st, a.question, a.contributor, a.machine, a.trust_tool))
    elif a.cmd == "check-receipts":
        print(check_receipts(st, a.answer, a.contributor))
    elif a.cmd == "compare":
        _print(compare(st, a.run_a, a.run_b))
    elif a.cmd == "status":
        _print(derive_status(st))
    elif a.cmd == "exchange":
        _print(exchange(st, Store(a.to), a.hashes, a.closure))
    elif a.cmd == "demo-s2":
        s = setup_s2(st)
        rh = run_question(st, s["absence_q"], a.contributor, a.machine)
        r = st.get_record(rh)
        _print({"tool": s["tool"], "fixture_pages": s["text"], "question": s["absence_q"],
                "run": rh, "status": r["status"],
                "controls_passed": all(c["passed"] for c in r["controls"]),
                "answer": output_of(r), "answer_bytes": st.get(output_of(r)).decode("utf-8"),
                "machine": r["machine"]})
    return 0


if __name__ == "__main__":
    sys.exit(main())
