# Changes and sources — Add P2MR structural-rejection and OP_EQUAL result vectors for 0xc2 leaves

All 16 p2mr rows in the 0xc2 vectors use control byte 0xc3 at depths 0-2 and none tests a rejection or depth 128. The 18 OP_EQUAL scripts all end with it, so the result bytes are never checked. Add the missing rows.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-tapscript-c2.md` | Records, in the test vector description, the P2MR structural cases and the OP_EQUAL result check that the current vectors do not exercise. | [FND-193974](https://shrincs.review/findings/FND-193974/) · [FND-308666](https://shrincs.review/findings/FND-308666/) |