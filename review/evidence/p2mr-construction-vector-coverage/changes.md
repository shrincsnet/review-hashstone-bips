# Changes and sources — Add long-script and first-pair grouping vectors to BIP 360 construction tests

No construction vector has a leaf script of 253 bytes or more, so the three-byte compact_size length is never tested. All five three-leaf examples also group leaves 1 and 2, so a wallet that always groups the last two leaves passes every vector. This PR adds vectors for both gaps.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360/ref-impl/python/p2mr.py` | Adds tests for leaf scripts of 252, 253 and 300 bytes (including the three-byte length prefix) with control-block replay to the root. | [FND-315464](https://shrincs.review/findings/FND-315464/) |
| `bip-0360/ref-impl/python/p2mr.py` | Adds a three-leaf tree that pairs leaves 0 and 1, checking its root and control blocks against hand-built expectations. | [FND-316536](https://shrincs.review/findings/FND-316536/) |