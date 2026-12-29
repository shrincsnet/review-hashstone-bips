# Changes and sources — Replace OP_SUCCESS127 leaf endings in P2MR pqc construction vectors

Every leaf with a priv_key in p2mr_pqc_construction.json is a 0xc0 script ending in 0x7f, so it can be spent with an empty stack. A node mined all 11 such spends. The vectors should use a real check such as OP_CHECKSIG in a 0xc2 leaf, or the file and the BIP should state that 0x7f is a placeholder.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360/ref-impl/common/tests/data/p2mr_pqc_construction.json` | Added a top-level note stating the 0x7f leaves are OP_SUCCESS placeholders that anyone can spend; the test_vectors data is unchanged. | [FND-309230](https://shrincs.review/findings/FND-309230/) |
| `bip-0360.mediawiki` | Added a note in the Test Vectors section warning that the pqc vector leaves ending in 0x7f are anyone-can-spend placeholders. | [FND-309230](https://shrincs.review/findings/FND-309230/) |