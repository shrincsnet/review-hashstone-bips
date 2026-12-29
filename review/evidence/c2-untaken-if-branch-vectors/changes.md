# Changes and sources — Add 0xc2 vectors for a 48-byte SHRINCS check in an unexecuted OP_IF branch

No current 0xc2 vector or test places a 48-byte SHRINCS check in an unexecuted branch. A validator that charges 750 or verifies it before execution would pass every stored test while wrongly rejecting valid spends. This PR adds fixed-expectation vectors for the valid and invalid cases.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-tapscript-c2.md` | States explicitly that signature opcodes in untaken conditional branches are neither charged nor verified, fixing the expected behavior that a 48-byte SHRINCS check in a dead branch must follow. | [FND-325051](https://shrincs.review/findings/FND-325051/) |