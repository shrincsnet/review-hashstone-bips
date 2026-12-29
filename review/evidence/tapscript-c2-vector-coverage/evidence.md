# Recorded evidence — Add empty-vector, timelock and OP_CODESEPARATOR vectors for leaf version 0xc2

Question: Should the leaf 0xc2 vectors cover an unsatisfied OP_CHECKSIG pushing the empty vector, the two timelock opcodes, and OP_CODESEPARATOR in unexecuted and repeated positions?

## FND-315785 — No leaf 0xc2 vector tells the empty vector an unsatisfied OP_CHECKSIG pushes from a one-byte zero

- Severity: **informational** · Reviews: 2
- Full record: [FND-315785](https://shrincs.review/findings/FND-315785/)

The leaf 0xc2 draft says an unsatisfied OP_CHECKSIG pushes the empty vector. In the 12 vector rows where that happens the result is read only as a number, by OP_NOT or OP_CHECKSIGADD. An interpreter that pushes one byte 00 instead gives the recorded result on every row.

### What is happening

This concerns the test vectors for leaf version 0xc2, not the SHRINCS scheme itself. An `OP_CHECKSIG` is unsatisfied in 12 of the 200 rows of test-vectors.json. In nine the result goes to `OP_NOT`, in three to `OP_CHECKSIGADD`. Both read it as a number, and a single zero byte reads as zero just like the empty vector. No row checks that the element is empty.

### Why it matters

It is a coverage gap; the text is clear. An interpreter that pushes one zero byte matches all 200 recorded results, yet rejects a valid spend of a script such as `<pk> OP_CHECKSIG OP_NOTIF ... OP_ENDIF` with an empty signature, because `OP_NOTIF` refuses that byte.

## FND-315942 — No leaf 0xc2 vector contains OP_CHECKLOCKTIMEVERIFY or OP_CHECKSEQUENCEVERIFY; all rows set both flags

- Severity: **informational** · Reviews: 2
- Full record: [FND-315942](https://shrincs.review/findings/FND-315942/)

The leaf 0xc2 draft keeps BIP342's definition of the two timelock opcodes and names their 5-byte number limit. None of the 200 leaf scripts in its vector file contains either opcode, so an interpreter that ignores them in this leaf version gives every recorded result.

### What is happening

This concerns the test vectors for leaf version 0xc2, not the SHRINCS scheme itself. None of the 200 leaf scripts in test-vectors.json contains either timelock opcode, executed or not, although every row's flags list both timelock rules. Every transaction has lock time 0 and every input has sequence 0. So no row checks a timelock, or its 5-byte limit, in this leaf version.

### Why it matters

It is a coverage gap; the text is clear. An interpreter that ignores both opcodes in this leaf version, or limits their operand to 4 bytes, matches all 200 recorded results. A 4-byte limit would reject lock times from 2^31 (January 2038) on, which need 5 bytes.

## FND-316957 — No p2mr_spending vector tests OP_CODESEPARATOR in an unexecuted OP_IF branch or multiple executed separators

- Severity: **informational** · Reviews: 2
- Full record: [FND-316957](https://shrincs.review/findings/FND-316957/)

All spending leaf scripts are push32+CHECKSIG, OP_1, OP_RETURN or a 6-byte push; the 200 c2 vectors test only codesep_pos 0, never an unexecuted or second separator, so static counting passes every vector.

### What is happening

No pinned vector separates those words. The P2MR spending vectors contain
no separator and no conditional branch, and the tapscript-c2 vectors test
only separator position 0, where counting every separator, taking the
first executed one and taking the last executed one all agree.

### Why it matters

Only as coverage: the specification text is correct and no pinned
implementation is shown to diverge, so this is informational. A wrong
implementation that counts separators statically would still pass every
pinned vector.
