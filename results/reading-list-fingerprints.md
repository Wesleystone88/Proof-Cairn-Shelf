# Reading-list fingerprints on the ladder (Framework experiment 2a)

2026-11-30. FRAMEWORK.md Addendum 6, gap 2. Tool: `tools/reading_list_fingerprint.py`.

**The check held.** After renumbering the ladder export's ids, the **portable** fingerprint of
`Ladder.odd_meets_gauss`'s reading list is identical, and so is the portable hash of **every one
of the 58,031 declaration lines**. The shelf-local fingerprint changed, as it may.

| | Original | Renumbered |
|---|---|---|
| Export | `ladder.ndjson`, sha256 `4a673ad4…`, 347,855,257 bytes | `ladder-reemitted.ndjson`, sha256 `d1acbb3d…`, 356,038,114 bytes |
| Index fingerprint | `ad5b05a0…` | `2a7d1aef…` |
| Portable fingerprint | `c0e5033d…` | `c0e5033d…` **same** |
| Top's own hash (statement only) | `561f55b3…` | `561f55b3…` **same** |
| Shelf-local fingerprint | `53f197b6…` | `d9f863b8…` different |
| Declarations on the list | 12 | 12 |

The two `--all-portable` files are byte for byte equal (sha256
`5911f1e142109ce2ec1da4f220fbbac0fa25ef634779112e64f04dbd39a25fc4`, 58,031 entries each; they
are not kept in the repository).

The renumbered file was made with `tests/reemit_export.py`: every name, level and expression
gets a new number and the lines are reordered; declarations keep their order among themselves.

## What the fingerprint covers

Exactly the reading list: the 12 declarations met from the top's statement that are not theorems.
**The top is not in the list**; it has its own hash beside it (its statement only, for a theorem).
This follows Addendum 6's words ("the listed declarations") and differs from the first draft,
which counted the top into the list.

## Limits

- It records the syntax of the declarations, not their meaning. Renaming a bound variable
  changes it.
- A reading list says what to read, not whether those definitions are right.
- The same author wrote the tool, the re-emitter and this check (Claude, in chat and in Claude
  Code), with a review by Codex that ran nothing. Both index builds used the Python builder.

## Both runs' output

Original:

```json
{
 "declarations": 12,
 "index_fingerprint": "ad5b05a059cb18b1f34386a995227ea7e9d45d7cb5ca9550512fc52a994d780d",
 "lines": 333,
 "portable": "c0e5033d7a4495040598ca5dbe9ee6cb4763ade8755536e94f35b4a1cd42ef06",
 "shelf_local": "53f197b623ee6c1eb11229e8ee69f9c697177853cce9af194f79a3419d7112b0",
 "top": "Ladder.odd_meets_gauss",
 "top_portable": "561f55b3190f5b25f5db86146e49fa48b79bf9d7ae57f21c8fc4c9ea437a02ff",
 "top_portable_covers": "statement only"
}
```

Renumbered:

```json
{
 "declarations": 12,
 "index_fingerprint": "2a7d1aef3e163350fff1e6b64f01e8b39468d7d0061ec3ea62d4600b64986fb2",
 "lines": 333,
 "portable": "c0e5033d7a4495040598ca5dbe9ee6cb4763ade8755536e94f35b4a1cd42ef06",
 "shelf_local": "d9f863b859c3aac37d72f5bcb0b1bbbdcedcde9998f4b4734762b8f85736a3da",
 "top": "Ladder.odd_meets_gauss",
 "top_portable": "561f55b3190f5b25f5db86146e49fa48b79bf9d7ae57f21c8fc4c9ea437a02ff",
 "top_portable_covers": "statement only"
}
```
