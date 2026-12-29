# Reproduction — Add missing BIP 360 spending vectors for non-P2MR OP_2 outputs and depth-0 empty signature

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360/ref-impl/python/p2mr.py`

## Cited source locations

- `bip-0360.mediawiki:192-221` (`P2MR output: SegWit version 2 byte, scriptPubKey OP_2 OP_PUSHBYTES_32, 32-byte witness program`) — FND-317150
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:1-1612` (`p2mr_spending.json: 12 valid inputs and 11 invalid rows, all scriptPubKeys 5220<32 bytes>`) — FND-317150
- `bip-0360/ref-impl/python/p2mr.py:468-483` (`BIP360_tests loads only p2mr_construction.json and p2mr_pqc_construction.json`) — FND-317150
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:1598-1610` (`p2mr_spend_depth_zero_missing_signature: 2-element witness [script, c1], expected missing signature`) — FND-316921
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:160-187` (`Valid depth-0 OP_CHECKSIG spend: witness [signature, script, c1]`) — FND-316921
- `bip-0360.mediawiki:225-239` (`Annex removal, script and control block selection, execution with remaining stack elements`) — FND-316921

## Suggested fix for FND-317150

Add invalid rows whose spent output is OP_2 with a 0-, 1-, and 41-byte push, each expecting a result that distinguishes a non-witness legacy script from a Pay-to-Merkle-Root spend.

## Suggested fix for FND-316921

Add an invalid spend mirroring the existing one with witness
`["", script, c1]` over the same leaf, expecting rejection through the
empty-signature path, pinning the two failure modes separately.
