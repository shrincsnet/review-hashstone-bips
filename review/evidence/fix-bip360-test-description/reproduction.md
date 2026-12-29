# Reproduction — Correct BIP 360 description of Python tests and signed-spend vectors

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360.mediawiki`

## Cited source locations

- `bip-0360.mediawiki:326-332` (`Test Vectors and Reference Code: names p2mr_construction.json; says a Python test spends with a secp`) — FND-311011
- `bip-0360/ref-impl/python/p2mr.py:1-487` (`Whole file: construction-only docstring (L2), hashing and control block (L83-153), Bech32m, BIP360_t`) — FND-311011
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:1-187` (`File comment (L3: BIP 340 signing with all-zero aux) and the signed depth-zero OP_CHECKSIG input, tx`) — FND-311011
- `bip-0360.mediawiki:403-405` (`Changelog 0.12.1: Python example for construction of outputs and control blocks; Rust and JS example`) — FND-311011
- `bip-0360/ref-impl/python/p2mr.py:468-483` (`BIP360_tests: opens p2mr_construction.json and p2mr_pqc_construction.json only`) — FND-311011

## Suggested fix for FND-311011

Name p2mr_spending.json in this section as the signed-spend vectors, and either reword line 332 to say the Python code covers construction only or add a test that replays the fixture's signed inputs.
