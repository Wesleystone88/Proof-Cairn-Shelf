"""Proof Shelf MVP: the operations ("the tool").

The runner copies this file's exact bytes out of the shelf into a fresh, empty
folder together with ONLY the inputs a question declares, then runs:

    python -I shelf_ops.py OP PARAMS_JSON OUT_PATH INPUT_PATH...

Each operation writes one canonical JSON object to OUT_PATH:
    {"value": <result>}                       or
    {"value": <result>, "receipts": [...]}     for receipt-style operations.

Standard library only. Integers only (no floats). This file is a piece on the
shelf: questions name it by its sha256, so any edit makes a different tool.
"""
import hashlib
import json
import sys


def canon(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def read_bytes(path: str) -> bytes:
    with open(path, "rb") as f:
        return f.read()


def read_json(path: str):
    return json.loads(read_bytes(path).decode("utf-8"))


def lines_with_offsets(data: bytes):
    """Yield (line_no, offset, line_bytes_including_LF) for LF-terminated lines.
    A final line without LF is yielded too, without LF."""
    off, n = 0, 0
    while off < len(data):
        end = data.find(b"\n", off)
        stop = len(data) if end < 0 else end + 1
        n += 1
        yield n, off, data[off:stop]
        off = stop


# ---- S1: reuse ------------------------------------------------------------

def op_filter_even(params, inputs):
    d = read_json(inputs[0])
    return {"value": [x for x in d if x % 2 == 0]}


def op_filter_even_buggy(params, inputs):
    """S3 fault injection: drops the last even number. Controls still pass."""
    d = read_json(inputs[0])
    return {"value": [x for x in d if x % 2 == 0][:-1]}


def op_count(params, inputs):
    return {"value": len(read_json(inputs[0]))}


def op_sum(params, inputs):
    return {"value": sum(read_json(inputs[0]))}


def op_sort(params, inputs):
    return {"value": sorted(read_json(inputs[0]))}


# ---- T05: ordered and repeated inputs -------------------------------------

def op_subtract(params, inputs):
    return {"value": read_json(inputs[0]) - read_json(inputs[1])}


def op_add(params, inputs):
    return {"value": read_json(inputs[0]) + read_json(inputs[1])}


# ---- S2: receipt and absence ----------------------------------------------

def op_find_lines(params, inputs):
    """Receipt question: every line exactly equal to params["target"].
    Receipts carry a BYTE offset and length (cheap to check) as well as the
    1-based line number (informational only: finding line N needs a scan)."""
    data = read_bytes(inputs[0])
    want = params["target"].encode("utf-8") + b"\n"
    receipts = []
    for n, off, line in lines_with_offsets(data):
        if line == want:
            receipts.append({
                "input_index": 0,
                "offset": off,
                "length": len(line),
                "line_no": n,
                "line_sha256": hashlib.sha256(line).hexdigest(),
            })
    return {"value": {"found": len(receipts)}, "receipts": receipts}


def op_absent_line(params, inputs):
    """Absence question: does any line exactly equal params["target"]?"""
    data = read_bytes(inputs[0])
    want = params["target"].encode("utf-8") + b"\n"
    present = any(line == want for _, _, line in lines_with_offsets(data))
    return {"value": "present" if present else "absent"}


# ---- T12: interrupted execution -------------------------------------------

def op_fail_midway(params, inputs):
    """Writes a partial, non-canonical output and then dies."""
    with open(sys.argv[3], "wb") as f:
        f.write(b'{"value":[2,4')
    sys.exit(3)


OPS = {name[3:]: fn for name, fn in globals().items() if name.startswith("op_")}


def main(argv):
    op, params, out, inputs = argv[1], json.loads(argv[2]), argv[3], argv[4:]
    if op not in OPS:
        sys.stderr.write("unknown operation: %s\n" % op)
        return 2
    result = OPS[op](params, inputs)
    with open(out, "wb") as f:
        f.write(canon(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
