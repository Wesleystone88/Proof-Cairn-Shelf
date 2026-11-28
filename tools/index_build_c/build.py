#!/usr/bin/env python3
"""Build the compiled index builder (pcs_build.c). Installs nothing.

    python tools/index_build_c/build.py

Uses, in this order: the compiler named in CC; gcc or clang on PATH; the clang
that ships inside an installed Lean toolchain (~/.elan/toolchains). The program
goes to tools/index_build_c/bin/ (not committed).
"""
import glob
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "pcs_build.c")
EXE = os.path.join(HERE, "bin", "pcs-build" + (".exe" if os.name == "nt" else ""))


def find_compiler():
    """(path, extra link arguments)."""
    named = os.environ.get("CC")
    if named:
        return named, []
    for name in ("gcc", "clang"):
        p = shutil.which(name)
        if p:
            return p, []
    exe = "clang.exe" if os.name == "nt" else "clang"
    root = os.environ.get("ELAN_HOME", os.path.join(os.path.expanduser("~"), ".elan"))
    found = sorted(glob.glob(os.path.join(root, "toolchains", "*", "bin", exe)))
    if found:
        top = os.path.dirname(os.path.dirname(found[-1]))
        return found[-1], ["-L" + os.path.join(top, "lib")]
    return None, []


def build():
    cc, link = find_compiler()
    if not cc:
        sys.exit("no C compiler found (CC, gcc, clang, or a Lean toolchain's clang)")
    os.makedirs(os.path.dirname(EXE), exist_ok=True)
    cmd = [cc, "-O2", "-std=gnu11", "-Wall", "-Wextra", "-o", EXE, SOURCE] + link
    r = subprocess.run(cmd, capture_output=True, encoding="utf-8", errors="replace")
    if r.stderr.strip():
        sys.stderr.write(r.stderr)
    if r.returncode:
        sys.exit("the compiler failed (exit %d)" % r.returncode)
    return EXE, cc


if __name__ == "__main__":
    exe, cc = build()
    print("compiler: %s" % cc)
    print("built: %s" % exe)
