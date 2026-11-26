"""Make s2-big.txt: a larger, fully deterministic fixture for the receipt test.

50,000 lines "filler-NNNNN" with three special lines:
  line   777 = "beta"   (positive control target)
  line 12345 = "alpha"
  line 40001 = "alpha"
UTF-8, LF line endings, final LF. The expected sha256 is in FIXTURES.sha256;
the tests refuse to run if the bytes differ.
"""
import sys

SPECIAL = {777: b"beta", 12345: b"alpha", 40001: b"alpha"}


def make() -> bytes:
    out = bytearray()
    for n in range(1, 50001):
        out += SPECIAL.get(n, b"filler-%05d" % n) + b"\n"
    return bytes(out)


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "s2-big.txt"
    with open(path, "wb") as f:
        f.write(make())
