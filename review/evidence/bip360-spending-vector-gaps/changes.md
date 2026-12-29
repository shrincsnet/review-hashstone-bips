# Changes and sources — Add missing BIP 360 spending vectors for non-P2MR OP_2 outputs and depth-0 empty signature

All current rows in p2mr_spending.json spend a 34-byte OP_2 plus 32-byte push output, so a verifier that treats every OP_2 output as P2MR passes. The only depth-0 failure vector fails through OP_CHECKSIG underflow and never exercises the empty-signature path. This PR adds the missing invalid rows so both behaviours are pinned.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360/ref-impl/python/p2mr.py` | Adds a P2MR scriptPubKey recognizer and tests showing OP_2 outputs with 0-, 1- and 41-byte pushes (and OP_1 with 32 bytes) are not treated as P2MR. | [FND-317150](https://shrincs.review/findings/FND-317150/) |