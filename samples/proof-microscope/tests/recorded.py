"""Run a Microscope build under tools/receipt.py, so that every build leaves a record of its time and memory.

Receipts go to the folder named by PCS_RECEIPTS, or to a new temporary folder. Without psutil, which receipt.py
needs, the build still runs and says on standard error that it was not recorded.
"""
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(APP))


def build(name, arguments, timeout):
    """`python -I build_data.py ARGUMENTS`, recorded."""
    found = shutil.which("python")
    python = "python" if found and os.path.samefile(found, sys.executable) else sys.executable
    script = os.path.relpath(os.path.join(APP, "build_data.py"), REPO).replace(os.sep, "/")
    command = [python, "-I", script] + arguments
    if importlib.util.find_spec("psutil") is None:
        print("not recorded (no psutil): %s build" % name, file=sys.stderr)
    else:
        folder = os.environ.get("PCS_RECEIPTS") or tempfile.mkdtemp(prefix="pcs-receipts-")
        out = os.path.join(folder, "%s-%d.receipt.json" % (name, time.time_ns()))
        command = [sys.executable, "-I", os.path.join(REPO, "tools", "receipt.py"), "--out", out, "--"] + command
    subprocess.run(command, check=True, capture_output=True, timeout=timeout, cwd=REPO)
