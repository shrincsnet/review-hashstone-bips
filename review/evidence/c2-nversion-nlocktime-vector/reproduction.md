# Reproduction — Add a 0xc2 spend vector with non-default nVersion and nLockTime

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-tapscript-c2.md`

## Cited source locations

- `bip-tapscript-c2/test-vectors.json:1-202` (`200 shared rows`) — FND-200415
- `src/test/data/pq_script_assets.json:1-7490` (`168 asset rows`) — FND-200415
- `src/script/interpreter.cpp:1638-1639` (`SignatureHashSchnorr`) — FND-200415
- `bip-tapscript-c2.md:227-234` (`Signature message`) — FND-200415
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:1-1612` (`p2mr_spending transactions`) — FND-200415
- `test/functional/feature_tapscript_c2.py:175-206` (`spend / attempt_unmatched_single`) — FND-200415

## Suggested fix for FND-200415

Add at least one 0xc2 spend vector whose transaction has a version other than 2 and a lock time other than 0, with its expected result, so both fields are fixed by a published case.
