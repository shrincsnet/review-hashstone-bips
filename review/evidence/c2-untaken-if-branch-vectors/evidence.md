# Recorded evidence — Add 0xc2 vectors for a 48-byte SHRINCS check in an unexecuted OP_IF branch

Question: Should the 0xc2 test vectors include a 48-byte SHRINCS key OP_CHECKSIG in an untaken OP_IF branch, so validators that charge budget or verify before execution are caught?

## FND-325051 — No 0xc2 vector or test skips a 48-byte SHRINCS check in an untaken OP_IF branch

- Severity: **informational** · Reviews: 3
- Full record: [FND-325051](https://shrincs.review/findings/FND-325051/)

At b469e9c9, neither 0xc2 vector file nor the functional and unit tests put a 48-byte SHRINCS key OP_CHECKSIG in an unexecuted OP_IF branch. A validator that charges 750 or verifies it before execution passes every stored test while wrongly rejecting valid spends.

### What is happening

This concerns test coverage in the node and its vectors, not SHRINCS itself. Between the two vector files, the only conditional scripts are a minimal-argument OP_IF test and two unexecuted large pushes. None has a signature opcode in any conditional region, and the deterministic tests add no 48-byte SHRINCS check in a dead branch.

### Why it matters

A validator that charges 750 for a dead stateless check, or verifies it eagerly, passes every stored case. The first rejects a valid spend whose executed checks leave less than 750; the second rejects a valid spend with an invalid signature in the dead branch. The pinned interpreter itself is correct.
