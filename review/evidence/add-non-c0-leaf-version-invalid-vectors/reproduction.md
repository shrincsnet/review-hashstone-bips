# Reproduction — Add invalid P2MR spending vectors for non-0xc0 leaf versions

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360/ref-impl/python/test_p2mr_spending_leaf_versions.py`

## Cited source locations

- `bip-0360.mediawiki:224-239` (`Script Validation: witness count, annex, control block length, last bit, root comparison, execution`) — FND-315773
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:1456-1612` (`invalidSpending: the 11 failing rows`) — FND-315773
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:215-225` (`first valid input with control byte 0xfb (leaf version 0xfa): control block and comment`) — FND-315773
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:1438-1448` (`second valid input with control byte 0xfb (OP_RETURN script): control block and comment`) — FND-315773
- `bip-tapscript-c2/test-vectors.json:1-202` (`leaf 0xc2 vectors: 16 witnesses spend a witness version 2 output, all with control byte 0xc3`) — FND-315773

## Suggested fix for FND-315773

Add three invalid rows derived from the valid OP_RETURN row of leaf version 0xfa: a flipped Merkle path bit, a 34-byte control block, and control byte 0xfa.
