# Recorded evidence — Add one-leaf P2MR vector with a 33-byte control block

Question: Should the BIP 360 vectors and functional test include a one-leaf output spent with a Taproot-shaped 33-byte control block, expected to fail?

## FND-197786 — BIP 360 test vectors never spend a one-leaf output with a 33-byte control block

- Severity: **informational** · Reviews: 3
- Full record: [FND-197786](https://shrincs.review/findings/FND-197786/)

In the BIP 360 0.13.0 vectors and the node functional test, no case spends a one-leaf P2MR output with a Taproot-shaped 33-byte control block. A parser that falls back to that shape at exactly 33 bytes passes every pinned case.

### What is happening

This concerns the BIP 360 0.13.0 test data and the node's functional test, not the BIP text. No invalid case spends a one-leaf output with a 33-byte block. A verifier that also tries the Taproot reading at exactly 33 bytes would wrongly accept it and still pass every listed case.

### Why it matters

Only for people porting BIP 360 from Taproot code. A depth-one spend, which all valid vectors with 33 bytes cover, still verifies under the strict reading, so the fallback hides behind them. Such a parser would accept spends the BIP calls invalid. Impact is a test gap, informational.
