# Recorded evidence — Add missing BIP 360 spending vectors for non-P2MR OP_2 outputs and depth-0 empty signature

Question: Should the BIP 360 spending vectors include OP_2 outputs with 0-, 1-, and 41-byte pushes, and a depth-0 spend with an empty signature, so that verifiers cannot pass by treating every OP_2 output as P2MR or by relying on stack underflow alone?

## FND-317150 — BIP 360 spending vectors omit OP_2 outputs with 0-, 1-, and 41-byte pushes

- Severity: **informational** · Reviews: 2
- Full record: [FND-317150](https://shrincs.review/findings/FND-317150/)

In p2mr_spending.json all 12 valid inputs and 11 invalid rows spend a 34-byte scriptPubKey, OP_2 followed by a 32-byte push. No row uses OP_2 with a 0-, 1-, or 41-byte push, so a verifier that treats every OP_2 output as P2MR passes all 23 rows.

### What is happening

This finding is about the BIP 360 reference vectors, not the SHRINCS scheme. p2mr_spending.json has 12 valid spend inputs and 11 invalid rows. All 23 scriptPubKeys are the same 34-byte script: OP_2, a one-byte push of 32, and 32 bytes of data (lines 10-30, 1162-1178, 1402 and 1462-1602). No row uses OP_2 with a 0-, 1-, or 41-byte push, so the file never tests witness-program length recognition on an OP_2 output.

### Why it matters

A verifier checked only against this file can treat every OP_2 output as a Pay-to-Merkle-Root output, or drop the length bounds on witness programs, and still give the expected result on all 23 rows. The BIP 360 spending vectors leave that boundary untested.

## FND-316921 — Depth-0 P2MR failure vector tests OP_CHECKSIG underflow, never an empty-vector signature

- Severity: **informational** · Reviews: 3
- Full record: [FND-316921](https://shrincs.review/findings/FND-316921/)

The only depth-0 failure vector is a 2-element witness [script, c1], so OP_CHECKSIG never pops an empty signature; no ["", script, c1] vector pins the unsatisfied-signature path at depth 0.

### What is happening

The valid depth-0 spend has witness `[signature, script, c1]`, script
ending in OP_CHECKSIG (`p2mr_spending.json` L160-187). The only depth-0
failure, `p2mr_spend_depth_zero_missing_signature` (L1598-1610), decodes
to exactly `[script, c1]`, so OP_CHECKSIG fails on stack underflow before
popping any signature. No valid witness (12 inputs, 0 empty elements) and
no invalid spend (11 entries) carries an explicit empty-vector signature,
so that path is untested at depth 0 in this file.

### Why it matters

Underflow and a popped empty signature are distinct paths: the second
leaves a false value for the final stack check. An implementation that
mishandles the empty-signature case at depth 0 passes every vector here.
No consensus rule is misstated, so severity is informational: a concrete
test-coverage defect leaving a specified path untested.
