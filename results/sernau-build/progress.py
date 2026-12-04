import sys
sys.stdout.reconfigure(encoding="utf-8")
import re
import sys
import time

log = open(r"C:\sernau\build.log", "rb").read().decode("utf-8", "replace").replace("\r", "\n").splitlines()
built = [l for l in log if l.startswith(("✔", "⚠", "✖"))]
last = built[-1] if built else "(none)"
m = re.search(r"\[(\d+)/(\d+)\]", last)
print(time.strftime("%H:%M:%S"), "last:", last[:100])
errors = [l for l in log if l.startswith("error") or l.startswith("✖")]
print("errors so far:", len(errors), "| sorry warnings:", sum(1 for l in log if "sorry" in l.lower() and "warning" in l.lower()))
mem = open(r"C:\sernau\memwatch.log", "rb").read().decode("utf-16le", "ignore").splitlines()
print(mem[-1] if mem else "")
if m:
    done, total = int(m.group(1)), int(m.group(2))
    print("modules built of ours: %d of %d" % (done - 9048, total - 9048))
print("exit line:", [l for l in log if l.startswith("exit")])
