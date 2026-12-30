# Reproduction — Clarify that TapBranch hashes are sorted in the BIP 360 Merkle root listing

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360.mediawiki`

## Cited source locations

- `bip-0360.mediawiki:127-138` (`Design: script tree Merkle root listing`) — FND-327766
- `bip-0360.mediawiki:223-238` (`Script Validation: sorted TapBranch fold and root comparison`) — FND-327766
- `bip-0360/ref-impl/python/p2mr.py:91-119` (`tapbranch_hash, compute_merkle_root`) — FND-327766
- `bip-0360/ref-impl/common/tests/data/p2mr_construction.json` (`test_vectors, including p2mr_simple_lightning_contract`) — FND-327766
- `bip-0360/ref-impl/common/tests/data/p2mr_pqc_construction.json` (`test_vectors`) — FND-327766
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json` (`scriptPathSpending`) — FND-327766
- `src/script/interpreter.cpp:2075-2115` (`ComputeTapbranchHash, ComputeMerkleRootFromPath, ComputeP2MRMerkleRoot`) — FND-327766
- `src/script/interpreter.cpp:2238-2248` (`VerifyWitnessProgram: P2MR commitment check`) — FND-327766
- `src/test/data/pq_script_assets.json` (`rows with the P2MR flag and a success witness`) — FND-327766

## Suggested fix for FND-327766

Add a sentence to the listing saying that the two hashes in each TapBranch are sorted, smaller first, before hashing,
and point to lines 234-236. Swapping the operands at line 136 alone would not
help, because the right order depends on the hash values.
