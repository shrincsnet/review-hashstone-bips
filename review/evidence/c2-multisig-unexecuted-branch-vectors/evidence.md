# Recorded evidence — Add 0xc2 vectors for OP_CHECKMULTISIG in unexecuted branches

Question: Should the 0xc2 vectors pin that OP_CHECKMULTISIG(VERIFY) is ignored in an unexecuted branch and fails only when executed?

## FND-193649 — 0xc2 vectors and tests never put OP_CHECKMULTISIG in an unexecuted branch

- Severity: **informational** · Reviews: 3
- Full record: [FND-193649](https://shrincs.review/findings/FND-193649/)

bip-tapscript-c2.md keeps BIP342's rule that OP_CHECKMULTISIG and OP_CHECKMULTISIGVERIFY fail only when executed and are ignored in an unexecuted branch. Every 0xc2 vector and test with a fixed expected result runs the opcode. An implementation that rejects them in a false branch passes all of them.

### What is happening

Only the executed half is tested. Both vector files have one multisig leaf, 000000ae, which runs the opcode and fails, and the functional test does the same. No 0xc2 vector or test with a fixed expected result puts either opcode in a false branch.

### Why it matters

An implementation that rejects both opcodes wherever they appear, like the old disabled opcodes, keeps every stored verdict, yet rejects valid spends such as OP_0 OP_IF OP_CHECKMULTISIG OP_ENDIF OP_1, a consensus split. Done through the shared tapscript check, it hits leaf 0xc0 too. Bitcoin Core is correct; the risk is for implementations checked against these vectors.
