# Changes and sources — Add one-leaf P2MR vector with a 33-byte control block

No current vector spends a one-leaf P2MR output with a 33-byte control block, so a parser that falls back to the Taproot shape at that length passes every case. Add an invalid vector and mirror it in the functional test.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360/ref-impl/common/tests/data/p2mr_spending.json` | Adds a one-leaf output spent with a 33-byte control block (control byte plus 32 arbitrary bytes), expected to fail with a witness program mismatch, so verifiers that accept a Taproot-shaped block at exactly 33 bytes get caught. | [FND-197786](https://shrincs.review/findings/FND-197786/) |