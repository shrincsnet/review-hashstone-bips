# Changes and sources — Correct BIP 360 description of Python tests and signed-spend vectors

BIP 360 says one test of the Python implementation spends P2MR with a secp256k1 signature, but p2mr.py only builds outputs and control blocks. The section should name p2mr_spending.json as the signed-spend vectors and say the Python code covers construction only, or a replay test should be added.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360.mediawiki` | Describe the Python implementation as construction-only and point to p2mr_spending.json as the source of the signed-spend vectors, so the text matches what p2mr.py actually does. | [FND-311011](https://shrincs.review/findings/FND-311011/) |