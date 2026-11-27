# Stage 3b: id order and defined-before-use on the real RH export

| | |
|---|---|
| Run by | timmy on `timmy-pc-windows` (Windows 10, Python 3.10.6) |
| Spec | `questions/stage3b-order.json` sha256 `8c28d6c458ce3923bd6489eefb0edcc4f8598796e82767d053d6baa462e90521` |
| Export | `5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e`, 61570595788 bytes, 1080769508 lines, page table `c2ce6c33c2abe02ac83304ba1603c2eb175d445b6f4c1a170266c444a7dc6f36` (pages reused from stage 3) |
| One pass | 3540.9 s (order_check.py) |
| Second tool | awk (C:\Program Files\Git\usr\bin\awk.EXE), 8621.3 s |
| **Result** | **every expectation held** |

## 0. id_order: MATCH; awk BYTE-IDENTICAL

```
{"examples": [], "ie": {"count": 1065214335, "dense": true, "first": 0, "last": 1065214334, "out_of_order": 0}, "il": {"count": 21604, "dense": true, "first": 1, "last": 21604, "out_of_order": 0}, "in": {"count": 14065150, "dense": true, "first": 1, "last": 14065150, "out_of_order": 0}}
```

## 1. defined_before_use: MATCH; awk BYTE-IDENTICAL

```
{"checked": {"ie": 2131242100, "il": 2301801, "in": 93190960}, "examples": [], "forward": {"ie": 0, "il": 0, "in": 0}, "unknown_keys": []}
```

## Derived checks

| Check | Expected | Actual | |
|---|---|---|---|
| lines defining an id = all lines - 1 meta line - declarations | 1079301089 | 1079301089 | ok |
| ie: dense, so last = first + count - 1 | 1065214334 | 1065214334 | ok |
| il: dense, so last = first + count - 1 | 21604 | 21604 | ok |
| in: dense, so last = first + count - 1 | 14065150 | 14065150 | ok |

Full details: `stage3b-order.json`.
