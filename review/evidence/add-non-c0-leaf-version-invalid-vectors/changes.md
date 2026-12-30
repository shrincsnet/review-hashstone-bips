# Changes and sources — Add invalid P2MR spending vectors for non-0xc0 leaf versions

Currently the failing rows in p2mr_spending.json only use leaf version 0xc0 or an empty control block, and the two 0xfa spends are valid. A verifier that accepts a non-0xc0 leaf before validating the control block length, last bit and Merkle root would still pass all 23 rows. Add three invalid rows derived from the valid 0xfa OP_RETURN row so such a verifier fails the vectors.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360/ref-impl/python/test_p2mr_spending_leaf_versions.py` | Adds a test that derives three invalid spends (flipped Merkle path bit, 34-byte control block, control byte 0xfa) from the valid 0xfa-leaf vectors and checks each is rejected by the BIP 360 control block rules. | [FND-315773](https://shrincs.review/findings/FND-315773/) |