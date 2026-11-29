# Stage 4: the compiled builder on the real RH export

| | |
|---|---|
| Machine | `timmy-pc-windows`, Windows 10, Python 3.10.6 |
| Started, finished | 2026-11-29 15:51 UTC, 2026-11-29 16:15 UTC |
| Spec | `questions/stage4-compiled-real.json` sha256 `88e83c5725d2b1d9b3d2429afa4beab11107beed2ad93fbbe6687f424f910625` |
| Index folder | `D:/rh-index-pcs1-compiled` |
| **Result** | **every expectation held** |

Timings are rough: the PC was in use, and the builder ran at below-normal priority.

| Step | Expected | Actual | Result | Seconds |
|---|---|---|---|---|
| preflight | pinned files and stored export as pre-registered; 20 GB free for the index, 25 GB on C:; the index folder does not exist | {"pinned files match": {"spec": true, "errata": true, "builder": true, "feeder": true}, "stored export": true, "index drive free GB": 232.8, "C: free GB": 65.6, "index folder exists": false} | **MATCH** |  |
| build | 0 refused lines: both programs exit 0 and MANIFEST.json is written | {"builder exit": 0, "feeder exit": 0, "printed": "5a4ed377f562862271d3628ad5d7ac5f7b1e7c9e2d22821e25efca322f59fc54", "stderr": ""} | **MATCH** | 1427.3 |
| verify | every file matches the new MANIFEST.json when re-read from disk | {"files checked": 21, "wrong": [], "unlisted": []} | **MATCH** | 35.1 |
| fingerprint | 5a4ed377f562862271d3628ad5d7ac5f7b1e7c9e2d22821e25efca322f59fc54 | 5a4ed377f562862271d3628ad5d7ac5f7b1e7c9e2d22821e25efca322f59fc54 | **MATCH** |  |
| counts and source | recorded | {"counts": {"blob": 27330, "const": 1484733, "decl": 1468418, "exc": 0, "expr": 1065214335, "let": 2259622, "level": 21605, "name": 14065151, "rule": 8345, "us": 2260584}, "lines": 1080769508, "bytes": 61570595788, "sha256": "5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e"} | **INFO** |  |
