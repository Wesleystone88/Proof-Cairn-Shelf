#!/usr/bin/env python3
"""tools/spine.py with its walk done by a compiled program, for large indexes.

    python -I tools/spine_fast.py INDEX TOP [the options of tools/spine.py]

Only the walk that finds each declaration's direct uses is replaced
(tools/spine_c/spine_walk.c). Dominators, regions, folding, the report and the
brute-force check are spine.py's own code, unchanged. tests/check_spine_fast.py
shows the two give the same uses and the same reports.

The walker writes its uses to a temporary file (set TMPDIR/TEMP to move it) and
this program keeps them in memory, so --brute-force needs no second walk.
Standard library only; the compiler is found as for tools/index_build_c.
"""
import os
import subprocess
import sys
import tempfile
import time
from array import array

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "index_build_c"))
import build as CB          # noqa: E402  (index_build_c/build.py: finds a compiler)
import spine as SP          # noqa: E402

SOURCE = os.path.join(HERE, "spine_c", "spine_walk.c")
EXE = os.path.join(HERE, "spine_c", "bin", "spine-walk" + (".exe" if os.name == "nt" else ""))
END = 0xFFFFFFFF


def compile_walker():
    cc, link = CB.find_compiler()
    if not cc:
        sys.exit("no C compiler found (CC, gcc, clang, or a Lean toolchain's clang)")
    os.makedirs(os.path.dirname(EXE), exist_ok=True)
    r = subprocess.run([cc, "-O2", "-std=gnu11", "-Wall", "-Wextra", "-o", EXE, SOURCE] + link,
                       capture_output=True, encoding="utf-8", errors="replace")
    if r.stderr.strip():
        sys.stderr.write(r.stderr)
    if r.returncode:
        sys.exit("the compiler failed (exit %d)" % r.returncode)
    return EXE


class Uses:
    """{declaration row: the rows it uses}, held as one flat array."""

    def __init__(self, path):
        self.flat = array("I")
        with open(path, "rb") as f:
            size = os.path.getsize(path)
            if size % 4:
                raise SystemExit("the walker's output has %d stray bytes at the end" % (size % 4))
            self.flat.fromfile(f, size // 4)
        self.at, self.undefined = {}, []
        i = 0
        while True:
            if i + 2 > len(self.flat):
                raise SystemExit("the walker's output is not complete")
            d, k = self.flat[i], self.flat[i + 1]
            if d == END:
                self.undefined = list(self.flat[i + 2:i + 2 + k])
                break
            if d in self.at:
                raise SystemExit("the walker's output has two records for declaration row %d" % d)
            self.at[d] = (i + 2, k)
            i += 2 + k
        if i + 2 + k != len(self.flat):
            raise SystemExit("the walker's output is not complete")

    def __contains__(self, d):
        return d in self.at

    def __getitem__(self, d):
        start, k = self.at[d]
        return self.flat[start:start + k]


def walk(ix, top):
    exe = compile_walker()
    c = ix.counts
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "uses.u32")
        t0 = time.time()
        r = subprocess.run([exe, ix.folder.replace("\\", "/"), str(top), str(c["decl"]), str(c["name"]),
                            str(c["const"]), str(c["expr"]), out], stdout=sys.stderr)
        if r.returncode == 2:
            raise SP.ForwardUse("the walker found a use of a later row")
        if r.returncode:
            sys.exit("the walker failed (exit %d)" % r.returncode)
        sys.stderr.write("walk: %.0f s, %d bytes of uses\n" % (time.time() - t0, os.path.getsize(out)))
        return Uses(out)


def spine(ix, top_full, keep=False):
    """spine.spine, with the uses coming from the compiled walk."""
    g = SP.IndexGraph(ix)
    top = g.top_decl(top_full)
    uses = walk(ix, top)
    g.undefined = set(uses.undefined)
    g.uses = uses.__getitem__
    idom, depth, reached = SP.dominators(top, range(top, -1, -1), uses.__getitem__)
    return g, top, idom, depth, reached, uses


def main(argv=None):
    SP.spine = spine
    return SP.main(argv)


if __name__ == "__main__":
    sys.exit(main())
