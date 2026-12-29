# Changes and sources — Add missing P2MR spending vectors for non-empty scriptSig and depth-0 unknown leaf

Every row in p2mr_spending.json uses an empty scriptSig, and the only depth-0 spends are 0xc0 CHECKSIG cases. A verifier that ignores scriptSig on witness v2, or that assumes 0xc0 at depth 0, therefore passes all rows. Adding two rows closes both gaps without changing the spec text.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360/ref-impl/python/test_p2mr_vector_gaps.py` | New test for a depth-0 spend of an unknown 0xfa leaf (succeeds, not executed) and for a non-empty scriptSig on a native P2MR spend (rejected). | [FND-327011](https://shrincs.review/findings/FND-327011/) · [FND-327016](https://shrincs.review/findings/FND-327016/) |