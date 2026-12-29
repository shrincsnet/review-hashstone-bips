# Reproduction — Add non-32-byte v2 program and depth-0 CHECKSIGVERIFY vectors to P2MR spending tests

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360.mediawiki`

## Cited source locations

- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:4-30` (`scriptPathSpending valid groups; every scriptPubKey is 5220 plus a 32-byte program, and the invalidS`) — FND-316930
- `bip-0360.mediawiki:209-223` (`scriptPubKey OP_2 OP_PUSHBYTES_32 hash with 32-byte root; script validation premised on version 2 wi`) — FND-316930
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:1-1612` (`Complete 12-valid and 11-invalid spending-vector census`) — FND-317097
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:159-187` (`Only valid depth-0 spend: OP_CHECKSIG with one-byte control block`) — FND-317097
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:1458-1469` (`Non-empty altered-signature rejection at depth 1`) — FND-317097
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:1598-1609` (`Only invalid depth-0 spend: missing signature with OP_CHECKSIG`) — FND-317097
- `bip-0360.mediawiki:219-239` (`Script Validation: control block, Merkle proof and BIP 342 execution`) — FND-317097
- `bip-0360.mediawiki:169-169` (`Version 0.13.0 restores normal depth-zero script execution`) — FND-317097

## Suggested fix for FND-316930

Add spending vectors that spend nonzero version 2 programs of a few non-32 lengths, for example 20, 31, 33 and 40 bytes, with an empty or arbitrary witness, expecting success under unknown-witness rules, plus the all-zero program at one such length expecting failure. Those cases fail exactly the length-blind dispatcher and pass the length-exact one.

## Suggested fix for FND-317097

Add a depth-0 valid spend of <32-byte key> OP_CHECKSIGVERIFY OP_TRUE and a matching altered non-empty signature rejection. Recompute the Merkle root and signature for the changed script.
