#!/usr/bin/env python3
"""Time name lookup with and without ../codex-lane/patches/names.patch, and count the
names the patched lookup finds ambiguous.

    python -I tools/names_speed.py draw  TOOLS_DIR INDEX NAMES.json
    python -I tools/names_speed.py time  TOOLS_DIR INDEX NAMES.json OUT.json [--singles N]
    python -I tools/names_speed.py ambiguous PATCHED_TOOLS_DIR INDEX OUT.json

TOOLS_DIR is the folder holding the index_read.py to be timed (with or without the
patch), so one script times both. "draw" takes 1,000 constant names with a fixed
seed. "time" runs (a) one lookup per name, N of them, and (b) one bulk lookup of
all the names, and checks every returned id against the id that was drawn: single
results are counted as correct, missing (None) or wrong (another id), the whole bulk
map is compared with the drawn ids, and the exit code is 1 unless all are correct. "ambiguous" counts, over every constant of the export, the printed
names that the patched lookup would match to more than one name id. Standard
library only.
"""
import argparse
import json
import random
import sys
import time

SEED = 20261201


def load(tools):
    sys.path.insert(0, tools)
    import index_read
    return index_read


def const_ids(ix):
    for d in range(ix.counts["decl"]):
        for row in ix.decl_consts(d):
            yield row[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("draw", "time", "ambiguous"))
    ap.add_argument("args", nargs="+")
    ap.add_argument("--singles", type=int, default=1000)
    a = ap.parse_args()

    if a.cmd == "draw":
        tools, index, out = a.args
        IR = load(tools)
        ix = IR.Index(index, check=False)
        ids = sorted(set(const_ids(ix)))
        picked = random.Random(SEED).sample(ids, 1000)
        with open(out, "x", encoding="utf-8", newline="\n") as f:
            json.dump({"seed": SEED, "drawn_from": len(ids), "names": [ix.name_full(i) for i in picked],
                       "ids": picked}, f, ensure_ascii=False)
        print("drew 1000 of %d constant names" % len(ids))
    elif a.cmd == "time":
        tools, index, names_path, out = a.args
        IR = load(tools)
        with open(names_path, encoding="utf-8") as f:
            drawn = json.load(f)
        names, ids = drawn["names"], drawn["ids"]
        want = dict(zip(names, ids))
        ix = IR.Index(index, check=False)
        patched = hasattr(ix, "name_lean")
        ix.find_name(names[0])                      # one unmeasured lookup, to bring the files into memory
        refused, singles, missing, wrong, correct = 0, [], 0, 0, 0
        for q in names[:a.singles]:
            t = time.perf_counter()
            try:
                got = ix.find_name(q)
            except IR.BadIndex:
                refused += 1
                got = False
            singles.append(time.perf_counter() - t)
            if got is None:
                missing += 1
            elif got is not False:
                if got == want[q]:
                    correct += 1
                else:
                    wrong += 1
        ix.close()
        ix = IR.Index(index, check=False)           # a fresh name cache for the bulk lookup
        t = time.perf_counter()
        try:
            mapping, bulk_error = ix.find_names(names), None
        except IR.BadIndex as e:
            mapping, bulk_error = None, str(e)
        bulk = time.perf_counter() - t
        found = None if mapping is None else len(mapping)
        bulk_missing = bulk_wrong = bulk_correct = None
        if mapping is not None:
            bulk_missing = sum(1 for q in names if mapping.get(q) is None)
            bulk_correct = sum(1 for q in names if mapping.get(q) is not None and mapping[q] == want[q])
            bulk_wrong = len(names) - bulk_missing - bulk_correct
        result = {"patched": patched, "singles": len(singles), "singles_seconds": sum(singles),
                  "singles_median": sorted(singles)[len(singles) // 2], "singles_min": min(singles),
                  "singles_max": max(singles), "singles_refused": refused, "singles_missing": missing,
                  "singles_wrong": wrong, "singles_correct": correct, "bulk_seconds": bulk,
                  "bulk_found": found, "bulk_missing": bulk_missing, "bulk_wrong": bulk_wrong,
                  "bulk_correct": bulk_correct, "bulk_error": bulk_error}
        result["correct"] = (refused == missing == wrong == 0 and correct == len(singles)
                             and bulk_error is None and bulk_missing == 0 and bulk_wrong == 0)
        with open(out, "x", encoding="utf-8", newline="\n") as f:
            json.dump(result, f, ensure_ascii=False, indent=1)
        print(json.dumps(result, ensure_ascii=True))
        sys.exit(0 if result["correct"] else 1)
    else:
        tools, index, out = a.args
        IR = load(tools)
        ix = IR.Index(index, check=False)
        wanted = {ix.name_full(i) for i in const_ids(ix)}
        consts = set(const_ids(ix))
        print("%d constants, %d different printed names" % (len(consts), len(wanted)), flush=True)
        first, more = {}, {}
        for i in range(1, ix.counts["name"]):
            full = ix.name_full(i)
            spellings = {full, ix.name_lean(i)}     # what the patched lookup matches an unquoted query against
            for s in spellings:
                if s in wanted:
                    if s not in first:
                        first[s] = i
                    else:
                        more.setdefault(s, [first[s]]).append(i)
            if i % 1000000 == 0:
                print("  %d names" % i, flush=True)
        both = sum(1 for ids in more.values() if sum(1 for j in ids if j in consts) > 1)
        examples = []
        for s in sorted(more)[:: max(1, len(more) // 10)][:10]:
            examples.append({"name": s, "ids": [
                {"id": j, "constant": j in consts, "parts": ix._typed_parts(j)} for j in more[s][:3]],
                "id_count": len(more[s])})
        result = {"constants": len(consts), "names_in_table": ix.counts["name"] - 1, "printed_names": len(wanted),
                  "ambiguous": len(more), "ambiguous_between_two_constants": both, "examples": examples}
        with open(out, "x", encoding="utf-8", newline="\n") as f:
            json.dump(result, f, ensure_ascii=False, indent=1)
        print("ambiguous: %d (%d between two constants)" % (len(more), both))


if __name__ == "__main__":
    main()
