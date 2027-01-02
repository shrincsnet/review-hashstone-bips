# Changes and sources — Validate script and leaf version types in p2mr.py tapleaf_hash

Today the reference code applies `& 0xfe` to the leaf version before any range check. Out-of-range values such as -62 or 256 therefore alias to valid versions instead of failing, and non-bytes scripts raise TypeError only late in hashing. This PR adds explicit type and range checks up front and leaves the masking question to the separate decision issue.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360/ref-impl/python/p2mr.py` | tapleaf_hash now rejects non-bytes scripts (TypeError) and leaf versions that are not ints in 0..255 (ValueError) before hashing, and new tests cover these cases plus an unchanged valid 0xc2 hash. | [FND-385902](https://shrincs.review/findings/FND-385902/) |