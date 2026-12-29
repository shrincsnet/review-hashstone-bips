# Changes and sources — Add empty-vector, timelock and OP_CODESEPARATOR vectors for leaf version 0xc2

The current 200 rows never separate an empty-vector push from a one-byte zero, never use OP_CHECKLOCKTIMEVERIFY or OP_CHECKSEQUENCEVERIFY, and only test a codesep_pos of 0. An interpreter that ignores these behaviours passes every row. This PR adds targeted rows for each.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-tapscript-c2/pending-vectors.md` | Lists the empty-vector, timelock and OP_CODESEPARATOR cases with exact script bytes and expected outcomes, for generation with the reference implementation. | [FND-315785](https://shrincs.review/findings/FND-315785/) · [FND-315942](https://shrincs.review/findings/FND-315942/) · [FND-316957](https://shrincs.review/findings/FND-316957/) |