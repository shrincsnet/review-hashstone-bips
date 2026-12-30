# Recorded evidence — Add invalid P2MR spending vectors for non-0xc0 leaf versions

Question: Should p2mr_spending.json include failing rows that exercise control block length, Merkle path, and control byte checks on a leaf version other than 0xc0?

## FND-315773 — p2mr_spending.json never fails the control block length or root check on a leaf version other than 0xc0

- Severity: **informational** · Reviews: 3
- Full record: [FND-315773](https://shrincs.review/findings/FND-315773/)

p2mr_spending.json's 8 failing rows with a script and a control block use leaf version 0xc0 (7) or an empty control block (1); its two 0xfa spends are valid. A verifier that accepts a non-0xc0 leaf before checking control block length, last bit and root gives the expected result on all 23 rows.

### What is happening

This concerns the BIP 360 test vectors, not SHRINCS itself. Eight invalid rows carry a script and a control block. Seven have leaf version 0xc0 (control byte 0xc1 or 0xc0); in the eighth the control block is empty. The two spends of the unknown leaf version 0xfa (control byte 0xfb) are both valid. So no row fails the length rule or the root comparison, nor the last-bit rule, on a leaf version other than 0xc0.

### Why it matters

A verifier that accepted every other leaf version before these three checks would give the expected result on all 23 rows. It would also accept a 0xfb control block whose path does not lead to the witness program. The text is clear, and I examined no implementation for this mistake; the vectors would not reveal it.
