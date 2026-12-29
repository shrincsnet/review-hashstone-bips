# Changes and sources — Add non-32-byte v2 program and depth-0 CHECKSIGVERIFY vectors to P2MR spending tests

Every spending vector uses OP_2 with a 32-byte program, so an implementation that applies P2MR validation to all v2 outputs would pass. No depth-0 vector exercises OP_CHECKSIGVERIFY success or bad-signature rejection. This PR adds vectors for both.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360.mediawiki` | Clarifies that P2MR validation applies only to 32-byte version 2 programs, giving non-32-byte test vectors a rule to cite. | [FND-316930](https://shrincs.review/findings/FND-316930/) |