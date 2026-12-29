# Recorded evidence — Add P2MR structural-rejection and OP_EQUAL result vectors for 0xc2 leaves

Question: Should the 0xc2 test vectors include P2MR control-byte, control-size and depth-128 cases, plus spends that check the bytes OP_EQUAL pushes?

## FND-193974 — c2 P2MR vectors never reject a 0xc2 control byte, a bad control size, or test depth 128

- Severity: **informational** · Reviews: 3
- Full record: [FND-193974](https://shrincs.review/findings/FND-193974/)

All 16 p2mr/ rows in the leaf version 0xc2 vectors use control byte 0xc3 at depths 0-2. No row in the 200 expects a P2MR control-bit or control-size rejection, and none spends a 0xc2 leaf at depth 128, so those BIP 360 structural rules are untested for 0xc2 in this file.

### What is happening

This is about those test vectors, not SHRINCS itself. All 16 P2MR rows use control byte 0xc3 at depths 0 to 2. No row expects a control-bit or control-size rejection, and none spends a 0xc2 leaf at depth 128. An implementation skipping the structural checks for 0xc2, or capping its path at depth 2, passes every row.

### Why it matters

Informational: the reference code enforces both rules, but a reader validating only against this file would never test them on a 0xc2 leaf. Clearing bit 0 of a valid row leaves its Merkle root unchanged, so only the missing check separates that spend from acceptance.

## FND-308666 — The 0xc2 vectors never check the bytes that OP_EQUAL pushes

- Severity: **informational** · Reviews: 3
- Full record: [FND-308666](https://shrincs.review/findings/FND-308666/)

All 18 scripts containing OP_EQUAL in bip-tapscript-c2/test-vectors.json end with it. A one-byte zero in place of empty, or 02 in place of 01, preserves their final truth values. A second comparison distinguishes each result.

### What is happening

This concerns the Hashstone script vectors, outside SHRINCS itself. All 18 scripts containing OP_EQUAL end with it. None checks that the result is empty for unequal inputs or exactly 01 for equal inputs.

### Why it matters

An interpreter could push one byte 00 for false and 02 for true and still match every recorded outcome. A later OP_EQUAL comparing the result with an empty element or 01 would detect either difference.
