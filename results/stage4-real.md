# Stage 4: the real export through the Python reference builder

| | |
|---|---|
| Run by | timmy |
| Machine | timmy-pc-windows |
| Started utc | 2026-11-28 03:51 UTC |
| Spec | {"path": "questions/stage4-real.json", "sha256": "f3f99ae8067b03efa1db5b3e845da5432aea95805c50979f17c73b79d46bc88a"} |
| Index folder | D:/rh-index-pcs1 |
| Fingerprint | **5a4ed377f562862271d3628ad5d7ac5f7b1e7c9e2d22821e25efca322f59fc54** |
| Seconds total | 5838.5 |
| Result | **every expectation held** |

| Step | Expected | Actual | Result | Seconds |
|---|---|---|---|---|
| preflight | spec, stage-3 answers and stored export are the pre-registered ones; at least 20 GB free for the index and 25 GB on C: | {"index drive free": "247.4 GB free (need 20)", "C: free": "61.9 GB free (need 25)"} | **MATCH** |  |
| build | the builder reads every line and writes a complete index (MANIFEST.json written); no line is refused | index 5a4ed377f562862271d3628ad5d7ac5f7b1e7c9e2d22821e25efca322f59fc54 | **MATCH** | 3724.9 |
| verify | every file matches MANIFEST.json when re-read from disk | all 21 files match | **MATCH** | 35.2 |
| counts | {"expr": 1065214335, "name": 14065151, "level": 21605, "decl": 1468418} | {"expr": 1065214335, "name": 14065151, "level": 21605, "decl": 1468418} | **MATCH** |  |
| fixed file sizes | {"expr.rows": 13847786355, "name.rows": 182846963, "name.off": 112521216, "name.line": 56260604, "level.rows": 194445, "level.line": 86420, "decl.rows": 36710450, "decl.off": 11747352, "linepos.u64": 2110888} | {"expr.rows": 13847786355, "name.rows": 182846963, "name.off": 112521216, "name.line": 56260604, "level.rows": 194445, "level.line": 86420, "decl.rows": 36710450, "decl.off": 11747352, "linepos.u64": 2110888} | **MATCH** |  |
| other file sizes | measured, not predicted | {"blob.dat": 811139, "blob.off": 218648, "const.rows": 19301529, "decl.dat": 147754939, "exc.dat": 0, "exc.line": 0, "exc.off": 8, "header.json": 530, "let.rows": 18076976, "name.dat": 75421437, "rule.rows": 133520, "us.u32": 9042336} | **INFO** |  |
| exception lines | 0 | 0 | **MATCH** |  |
| rebuilt export | {"sha256": "5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e", "bytes": 61570595788} | {"sha256": "5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e", "bytes": 61570595788} | **MATCH** | 1676.9 |
| survey from the index | 1e707f37c4ea29ccfda5ca81fa21be8474b6d59f881006b4373856a4b5d9e60b | 1e707f37c4ea29ccfda5ca81fa21be8474b6d59f881006b4373856a4b5d9e60b | **MATCH** | 0.6 |
| 32 stage-3 field answers from the index | every value SHA-256 equals stage 3's | 32 of 32 equal (one sweep for all) | **MATCH** | 399.5 |

Full details: `stage4-real.json`.
