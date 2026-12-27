# Reproduction — Add one-leaf P2MR vector with a 33-byte control block

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json`

## Cited source locations

- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json` (`invalidSpending (11 cases) and scriptPathSpending (11 inputs): control block sizes 1, 33, 65, 4097`) — FND-197786
- `bip-0360.mediawiki:229-238` (`Script Validation: control block length 1 + 32 * m, Merkle path from every 32 bytes after the contro`) — FND-197786
- `test/functional/feature_p2mr.py:194-217` (`invalid control block cases (depth-1 leaf, internal key inserted); one-leaf tree cases use only the `) — FND-197786

## Suggested fix for FND-197786

Add an invalid case: a one-leaf output spent with the control byte followed by 32 arbitrary bytes, expected to fail with a witness program mismatch. Mirror it in the functional test next to the 65-byte case.
