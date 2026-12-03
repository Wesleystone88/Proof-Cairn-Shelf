#!/usr/bin/env python3
"""tools/spine_below.py must not print a share that is below the 1% cutoff as 1% or round it to look
settled: review C18, line 21. The case: 2,155 of 216,558 declarations is 0.9951%, below 1%.

    python -I tests/check_spine_below_share.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
import spine_below as SB    # noqa: E402

failures = []


def check(got, want, what):
    ok = got == want
    print(("ok   " if ok else "FAIL ") + "%s: %r" % (what, got))
    if not ok:
        failures.append(what)


def main():
    if not hasattr(SB, "share"):
        print("FAIL spine_below has no share function")
        return 1
    check(SB.share(2155, 216558), "0.9951% (below 1%)", "2,155 of 216,558")
    check(SB.share(2165, 216558), "0.9997% (below 1%)", "just under: 100 * 2165 < 216558")
    check(SB.share(2166, 216558), "1.00%", "at least 1%: 100 * 2166 >= 216558")
    check(SB.share(2000, 216558), "0.92%", "well below: two decimals do not mislead")
    check(SB.share(163622, 216558), "75.56%", "an ordinary share")
    check(SB.share(1, 216558), "under 0.01%", "tiny")
    check(SB.share(99995, 10000000), "0.9999% (below 1%)", "never rounded up across the cutoff")
    print("%d failure(s)" % len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
