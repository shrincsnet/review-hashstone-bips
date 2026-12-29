# Recorded evidence — Add missing P2MR spending vectors for non-empty scriptSig and depth-0 unknown leaf

Question: Should p2mr_spending.json include an invalid non-empty-scriptSig spend and a valid depth-0 spend of an unknown 0xfa leaf, so verifiers that skip those checks fail the suite?

## FND-327011 — BIP 360 spending vectors never test a non-empty scriptSig on P2MR

- Severity: **informational** · Reviews: 3
- Full record: [FND-327011](https://shrincs.review/findings/FND-327011/)

All 12 valid and 11 invalid rows of p2mr_spending.json spend a native OP_2 32-byte P2MR output with an empty scriptSig. No invalid row expects the BIP 141 empty-scriptSig rejection, so a verifier that ignores scriptSig on witness v2 passes every row.

### What is happening

The shared spending vectors contain 12 valid spends and 11 invalid rows. Every one of the 23 spends uses an empty scriptSig, and none of the invalid rows expects the empty-scriptSig rejection. The boundary is simply absent from the file.

### Why it matters

A verifier checked only against this file could ignore scriptSig entirely on version 2 spends and still give the expected result on all 23 rows. That is exactly the kind of malleability check the vectors should pin down.

## FND-327016 — BIP 360 spending vectors never spend an unknown 0xfa leaf at depth 0

- Severity: **informational** · Reviews: 2
- Full record: [FND-327016](https://shrincs.review/findings/FND-327016/)

No: both 0xfa spends in p2mr_spending.json are at depth 1 with 33-byte control blocks, and the only depth-0 spends are 0xc0 CHECKSIG cases, so a verifier that assumes 0xc0 at depth 0 passes every vector.

### What is happening

The shared spending vectors spend an unknown-version leaf only at depth one, twice, and spend at depth zero only under the known version. The combination, unknown version at depth zero, never occurs, even though one of the depth-one cases already uses a script that would fail if executed.

### Why it matters

A verifier that quietly assumes the known version at depth zero, or executes the script there regardless of version, passes every vector in the file while rejecting a valid future-version spend. The vectors leave that interaction untested.
