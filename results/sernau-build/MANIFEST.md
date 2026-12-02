# Manifest of what was kept from C:\sernau

Made 2 December 2026 by Claude Code (JOB 85 of `prompts/CC-8-receipts.md`) just before `C:\sernau` was deleted. These are files we wrote there; the cloned repository (`grh-lean`, 15,071,236,157 bytes in 156,464 files, with its `.lake`) was not copied and is not ours.

**Citation for the build:** `results/sernau-check.md` (commit of the project, Lean and Mathlib versions, export size and sha256, index fingerprints).

## Scripts, in `tools/build-gate/`

| File | Size (bytes) | sha256 |
|---|---|---|
| `gate.ps1` | 3727 | `e75709e79f18657ff833e1e60c7d061a88dd0659cb66dc981c239272270e562e` |
| `watch.ps1` | 1171 | `80ad4ec1c7d4cbb9dfd68ed5cc4c812dd9f26ba6aaf03fc72d852df225ccfa5c` |

## Logs and small files, in `results/sernau-build/`

(`gate.log` and `memwatch.log` are UTF-16 as PowerShell wrote them; the others are text or empty marker files.)

| File | Size (bytes) | sha256 |
|---|---|---|
| `STOP_GATE` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `STOP_WATCH` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `build-attempt1.log` | 422 | `952805dff9d3c02cc8546fdc14f00b30ce859726c50db36efdaa424391e7c70e` |
| `build-attempt2.log` | 48510 | `eac05595e6693f3b9b36e48b9bc1be38653d9c2f2172b4d327c1cb20b43d274d` |
| `build-times.log` | 59 | `d8609e9a5f915f2c47602b591ff87a6fffd64cde2daa8dbfafb7923aa1d2eea5` |
| `build.log` | 13048 | `dfaae4368e2d7cd44abac1275cd8732d18a9aea411ee2fa12bbb38351f182c27` |
| `cache-get.log` | 68224 | `6291f41acc6c719cdc174e3a159e75d1d14aa51539ccb6ebae1b925c280ed80a` |
| `challenge-build.log` | 642 | `6989e2e4f1aab98a6d90a90abafdc8d10692e24fca07272759f78fc90991408a` |
| `elan-install.log` | 394 | `924f1515b63e47f7bbdbe94c55ddd0faaa4f8cb32c6f365d5aaa751390cf2bbd` |
| `gate.log` | 223798 | `25505ef08498e4bb5fc61dc80dac134c3313d426f0a222c67198ebe83f68e828` |
| `ix.err` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `ix.out` | 66 | `ad1f1ba433c238cc00ac11d60605e86f568926c57fbadfe081dc02e86c89ca45` |
| `ix.res.json` | 417 | `c85940224b0fdc6aa8c02f768792fed431f1bc10a20639fde6e0052fdb4cf89b` |
| `lc.err` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `lc.out` | 41 | `b4a5a2119e1d34b46527d63317f417c74261b65eeb93f14026389da2519c2ead` |
| `lc.res.json` | 283 | `06676515eccf83d9afcda86ca9801a3c10aebbe302dad60671cda9eb48bf9c24` |
| `memwatch.log` | 248548 | `ecd97d627822c501e381b999e09bd59290654af1a10250e7bc6b0914fe5c8ef8` |
| `printaxioms.out` | 435 | `2c7b168860c39a4b4afd417a327bbbd8a2a0615372655c5d4bd329fb06e7f3d5` |
| `progress.py` | 913 | `296d84d039600b2b45f17ee4a68171c59140d1700c94f451f3ecb85f5ebbe12d` |
| `runcheck.ps1` | 958 | `f71a3ccaff2e6d1eca453455217c64904ce2613398ac26e1041a907949d7f3c0` |
| `runcheck.py` | 884 | `1adeccea8d91b7497faffbba3c93bd728515ef3d1cdad54859305e1283e5fff2` |

## Files over 10 MB that we wrote there

None. The large files of this build are not in `C:\sernau`: the export `D:\sernau-export\grh.ndjson` (4,486,595,522 bytes, sha256 `a28b40e7e90aa8477b01294d0afce119d1756d42b582c17a009f85694493396e`) and `challenge.ndjson` (354,906,655 bytes, sha256 `36521fa07ed71ed1464c27d5639ffe588f6744cf302f1a4c3a3456aab36ac6b4`) stay on D:.
