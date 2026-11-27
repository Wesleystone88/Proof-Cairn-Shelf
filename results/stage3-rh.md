# Stage 3: the real RH export

| | |
|---|---|
| Run by | timmy on `timmy-pc-windows` (Windows 10, Python 3.10.6) |
| Spec | `questions/stage3-rh.json` sha256 `d6e1a89f38d34c5c5170f62669e2e91b4f3fe8ce10aee2ca62a9cd856066df62` |
| Ingest | 61570595788 bytes, 1080769508 lines, 14680 pages of 4194304 bytes, 811.8 s (zstandard module) |
| Payload SHA-256 | `5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e` (published value: matches) |
| Page table | `c2ce6c33c2abe02ac83304ba1603c2eb175d445b6f4c1a170266c444a7dc6f36` |
| One pass | 2911.7 s for all questions; scan 2902.0 s, 80959 marked expressions, 27330 fallback lines |
| **Result** | **SOME EXPECTATIONS FAILED: see below** |

| # | Question | Verdict | Receipts checked | Value sha256 |
|---|---|---|---|---|
| 0 | survey | MATCH |  | `1e707f37c4ea29cc` |
| 1 | duplicate_ids | MISMATCH |  | `971ed379811330ea` |
| 2 | field_openings TiedDataSAlt.host | MATCH | accept: 9 receipts, 551 lines, 17/14680 pages | `fba62ce278a102ca` |
| 3 | field_openings TiedDataSAlt.#1 | MATCH | accept: 0 receipts, 0 lines, 0/14680 pages | `7663184f597dd304` |
| 4 | field_openings TiedDataSAlt.cols | MATCH | accept: 233 receipts, 15434 lines, 151/14680 pages | `14b15cba7dfa3691` |
| 5 | field_openings TiedDataSAlt.full | MATCH | accept: 7 receipts, 471 lines, 14/14680 pages | `3b282c81f54a237f` |
| 6 | field_openings TiedDataSAlt.#4 | MATCH | accept: 0 receipts, 0 lines, 0/14680 pages | `7663184f597dd304` |
| 7 | field_openings TiedDataSAlt.provA | MATCH | accept: 20 receipts, 1281 lines, 28/14680 pages | `edd52a637077b0cc` |
| 8 | field_openings TiedDataSAlt.theta | MATCH | accept: 20 receipts, 1261 lines, 28/14680 pages | `edd52a637077b0cc` |
| 9 | field_openings TiedDataSAlt.twIn | MATCH | accept: 73 receipts, 4737 lines, 65/14680 pages | `19febf2015f06687` |
| 10 | field_openings TiedDataSAlt.n | MATCH | accept: 71 receipts, 4587 lines, 65/14680 pages | `57f79e31486561f8` |
| 11 | field_openings TiedDataSAlt.#9 | MATCH | accept: 0 receipts, 0 lines, 0/14680 pages | `7663184f597dd304` |
| 12 | field_openings TiedDataSAlt.thetaChr | MATCH | accept: 4 receipts, 327 lines, 11/14680 pages | `ff1908d4328d6e06` |
| 13 | field_openings TiedDataSAlt.chrVal | MATCH | accept: 1 receipts, 54 lines, 8/14680 pages | `c4c25dbb709bc613` |
| 14 | field_openings TiedDataSAlt.chrDt | MATCH | accept: 6 receipts, 454 lines, 14/14680 pages | `bbdea26da7b9d004` |
| 15 | field_openings TiedDataSAlt.#13 | MATCH | accept: 0 receipts, 0 lines, 0/14680 pages | `7663184f597dd304` |
| 16 | field_openings TiedDataSAlt.#14 | MATCH | accept: 0 receipts, 0 lines, 0/14680 pages | `7663184f597dd304` |
| 17 | field_openings TiedDataSAlt.chrPsi | MATCH | accept: 1 receipts, 55 lines, 8/14680 pages | `391b2f41f3418723` |
| 18 | field_openings TiedDataSAlt.#16 | MATCH | accept: 0 receipts, 0 lines, 0/14680 pages | `7663184f597dd304` |
| 19 | field_openings TiedDataSAlt.what₂ | MATCH | accept: 8 receipts, 569 lines, 17/14680 pages | `6cfe5cc1a71ba4d3` |
| 20 | field_openings TiedDataSAlt.inK | MATCH | accept: 5 receipts, 377 lines, 11/14680 pages | `c81d4d3e73486eaa` |
| 21 | field_openings TiedDataSAlt.geo | MATCH | accept: 4 receipts, 339 lines, 11/14680 pages | `91d72df8d156489b` |
| 22 | field_openings TiedDataSAlt.tw | MATCH | accept: 25 receipts, 1870 lines, 33/14680 pages | `63e7e954143aca85` |
| 23 | field_openings TiedDataSAlt.#21 | MATCH | accept: 0 receipts, 0 lines, 0/14680 pages | `7663184f597dd304` |
| 24 | field_openings TiedDataSAlt.g | MATCH | accept: 5 receipts, 349 lines, 12/14680 pages | `09d9230ff29d19ef` |
| 25 | field_openings TiedDataSAlt.#23 | MATCH | accept: 0 receipts, 0 lines, 0/14680 pages | `7663184f597dd304` |
| 26 | field_openings TiedDataSAlt.#24 | MATCH | accept: 0 receipts, 0 lines, 0/14680 pages | `7663184f597dd304` |
| 27 | field_openings DivT.Qp | MATCH | accept: 5 receipts, 734 lines, 15/14680 pages | `e87f066df6c3d4ad` |
| 28 | field_openings DivT.chr | MATCH | accept: 2 receipts, 100 lines, 8/14680 pages | `31266bec2652309a` |
| 29 | field_openings DivT.loc | MATCH | accept: 1 receipts, 50 lines, 7/14680 pages | `5122832a9b9d2e53` |
| 30 | field_openings DivT.inK | MATCH | accept: 5 receipts, 312 lines, 10/14680 pages | `37dd6b912fb0ac7d` |
| 31 | field_openings DivT.geo | MATCH | accept: 4 receipts, 273 lines, 10/14680 pages | `d7c343b6b8c01523` |
| 32 | field_openings OAt.geo | MATCH | accept: 2 receipts, 458 lines, 7/14680 pages | `8e6b4d1765d5115d` |
| 33 | field_openings OAt.lam | MATCH | accept: 3 receipts, 513 lines, 9/14680 pages | `2b5e45c952d7540f` |
| 34 | struct_fields GlobalTheory.Mem.Top.Bl.SpectralDataCompatible | RECORDED |  | `45f35829dd648054` |
| 35 | struct_fields Formalism.L2.JointsSAlt | RECORDED |  | `a47cf3aefad18683` |
| 36 | struct_fields Formalism.L2.HostDatumWithTies | RECORDED |  | `32b6fc8c702a8940` |
| 37 | struct_fields GlobalTheory.Mem.Top.Bl.BundleWitness | RECORDED |  | `68677c0dd37b36af` |
| 38 | struct_fields GlobalTheory.MiTop.BottomData.Pin | RECORDED |  | `dcb0b54e795c2a03` |

Forged receipts on real data (Formalism.L2.TiedDataSAlt.cols): renamed declaration: reject (declaration is Formalism.IndefR.pwOf_alt, not Formalism.IndefR.pwOf_alt_forged); dropped crumb: reject (trail breaks between 22088552 and 22088550)

Full details, including every answer's value: `stage3-rh.json`.
