# Recorded evidence — Add non-32-byte v2 program and depth-0 CHECKSIGVERIFY vectors to P2MR spending tests

Question: Should p2mr_spending.json cover non-32-byte SegWit v2 programs and OP_CHECKSIGVERIFY at depth 0?

## FND-316930 — No spending vector covers a non-32-byte SegWit v2 program

- Severity: **informational** · Reviews: 3
- Full record: [FND-316930](https://shrincs.review/findings/FND-316930/)

No: all 23 scriptPubKey values in the pinned BIP 360 spending vectors are OP_2 with a 32-byte program, so no vector verifies that 2-, 20-, 31-, 33- or 40-byte v2 programs stay unencumbered; an implementation applying P2MR validation to every OP_2 output would pass every vector.

### What is happening

The spending test vectors never exercise that boundary. Every one of the 23 output scripts in the file, valid and invalid cases alike, is version 2 with a 32-byte program. There is no spend of a 2-, 20-, 31-, 33- or 40-byte version 2 program, and no invalid case that would separate the two readings. So the vectors do not verify the unencumbered status of non-32-byte programs at all.

### Why it matters

Informational, because the rule itself is stated correctly. But an implementation dispatching on the version byte alone would reject spends other clients accept, and would pass every published spending vector while doing so. The dispatch condition separating the two behaviours is the one length no vector varies.

## FND-317097 — Depth-zero P2MR vectors omit OP_CHECKSIGVERIFY success and failure

- Severity: **informational** · Reviews: 2
- Full record: [FND-317097](https://shrincs.review/findings/FND-317097/)

All 12 valid and 11 invalid rows of p2mr_spending.json lack OP_CHECKSIGVERIFY. Depth 0 has one OP_CHECKSIG success and one missing-signature failure; its non-empty invalid-signature row is depth 1. No depth-0 VERIFY success or bad-signature rejection is covered.

### What is happening

This concerns BIP 360 reference test data, not SHRINCS itself. Its only valid depth-0 row uses OP_CHECKSIG, and its only depth-0 rejection omits the signature. The altered non-empty signature row is at depth 1. Across all 23 spending rows, no selected leaf script uses OP_CHECKSIGVERIFY or OP_TRUE.

### Why it matters

A verifier whose depth-0 OP_CHECKSIGVERIFY path leaves a result, skips execution, or accepts an altered signature can still match every current vector. That specific stack and termination behaviour is not pinned here.
