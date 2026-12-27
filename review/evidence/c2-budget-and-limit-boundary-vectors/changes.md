# Changes and sources — Add 0xc2 vectors pinning budget charging rules, boundary signatures, and script size limits

Current vectors keep their results if key costs change, OP_CHECKSIGADD is free, empty signatures are charged, or only the opcode-count limit is enforced. Add boundary vectors at exactly 0 and -1 budget, one-byte-signature rows at the 160 and 750 budgets, and a valid leaf script over 10,000 bytes.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-tapscript-c2.md` | Names the two legacy limits (10,000-byte script size, 201 non-push opcodes) that do not apply to 0xc2 leaves, so implementers can't carry either over. | [FND-196745](https://shrincs.review/findings/FND-196745/) |