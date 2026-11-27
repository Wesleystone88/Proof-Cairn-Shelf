# Mathematics Before Verification: Timothy's idea, as supplied

Timothy's idea. The write-up and prototype were written by **Timothy with GPT**, and are
filed here unchanged. **It is an idea, not a built tool.** See FRAMEWORK.md, Addendum 4 (2026-11-27), for what it is, how
it fits the shelf, and the hard parts.

| File | What it is | sha256 |
|---|---|---|
| `mathematics_before_verification.pdf` | the write-up: research draft version 0.1, 27 November 2026, 8 pages | `fe1aa299c2c8f9c5c4df2d40dec90c9e5fbed0d409759f24a8fe45f2be07901b` |
| `proof_engine/demo.py` | the Python/SymPy prototype | `d3f03f933323b0e4666d1133bc5e88eaf1b15136d1eb663121f7b9f4985c1acb` |
| `proof_engine/Generated.lean` | Lean source the prototype emits (needs Mathlib; **not yet compiled**) | `8263c218eb66547113d30fa90884ee5867ed566d6fb8c50c2aed1147809b65d2` |
| `proof_engine/proof.md` | the readable record the prototype emits | `360d5563a9dc54796a241610dbbf09433b59f71b023f2fd4da31cf79d0e8fd2e` |

The three prototype files are unchanged from `proof_engine.zip` (sha256
`1f49158a71579e094c1bcfb8fa1d5cc613107eb32417ac47760505c179ff5b60`).

**Checked on 27 November 2026:** with Python 3 and SymPy 1.14.0, `python demo.py` prints both
PASS lines. It regenerates `Generated.lean` and `proof.md` byte for byte, and rejects
"cancel a" without `a ≠ 0` (`Missing assumption: a ≠ 0`). **Not checked:** compiling
`Generated.lean`. It needs a Mathlib project, which comes first when work on this starts.
