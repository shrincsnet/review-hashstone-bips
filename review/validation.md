# Verification & Combined Compatibility — `bitcoin-hashstone/bips`

Pinned commit: `621d3bb8e3ccf8643a1313177a997361cb538d52`

## Per-Proposal Sandbox Checks

| Branch | Files changed | Lines (+/-) | Command | Result |
| --- | --- | --- | --- | --- |
| `proposal/waystone-tree-helper-bytes-check` | 1 | +13/-1 | `(cd bip-0360/ref-impl/python && python3 p2mr.py) && (cd bip-p521-schnorr && python3 reference.py)` | PASS |
| `proposal/bip350-v2-nonzero-padding-vector` | 2 | +26/-0 | `(cd bip-0360/ref-impl/python && python3 p2mr.py) && (cd bip-p521-schnorr && python3 reference.py)` | PASS |

## 3-Way Combined Merge Check

- Status: **CLEAN**
- Detail: All 2 proposal branches combined cleanly onto pinned main (2 total files touched).
- Combined changed files (2): `bip-0350.mediawiki`, `bip-0360/ref-impl/python/p2mr.py`
