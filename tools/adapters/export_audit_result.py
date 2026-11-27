"""Turn export-audit's JSON output into Proof-Cairn-Shelf canonical field answers,
so a second, independently written tool can be compared byte for byte.

    python -I export_audit_result.py EXPORT_AUDIT_OUT.json [STRUCT FIELD IDX ...]

For each structure field in export-audit's output, the canonical value is
    {"opened_in_proof": sorted names from "opened_in",
     "statement_only":  sorted names from "mentioned_in"}
which is the same shape lean_stream.py's field_openings answers use. Prints
one line per field: struct, field label, index, the value's sha256 and the
canonical value itself.

Field labels: export-audit names a field by its accessor (full name; the last
component is used here) or "#i" when it found no accessor.
"""
import hashlib
import json
import sys


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def values(audit):
    out = {}
    for struct, s in audit["structs"].items():
        for fname, f in s.get("fields", {}).items():
            label = fname if fname.startswith("#") else fname.rsplit(".", 1)[-1]
            v = {"opened_in_proof": sorted({o["decl"] for o in f.get("opened_in", [])}),
                 "statement_only": sorted({(m["decl"] if isinstance(m, dict) else m)
                                           for m in f.get("mentioned_in", [])})}
            out[(struct, label, int(f["index"]))] = v
    return out


def main(argv):
    with open(argv[1], "rb") as fh:
        audit = json.loads(fh.read().decode("utf-8"))
    vals = values(audit)
    for (struct, label, idx), v in sorted(vals.items()):
        print("%s\t%s\t%d\t%s\t%s" % (struct, label, idx, hashlib.sha256(canon(v)).hexdigest(),
                                      canon(v).decode("utf-8")))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
