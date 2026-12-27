# Changes and sources — Add 0xc2 vectors for OP_CHECKMULTISIG in unexecuted branches

The spec keeps BIP342's rule that these opcodes fail only when executed, but every vector with a fixed result executes them. Add paired success and failure vectors so an implementation that rejects them in a false branch is caught.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-tapscript-c2.md` | Documents that the multisig opcodes fail only when executed and are ignored in an unexecuted branch, with the two leaves that test vectors should pin. | [FND-193649](https://shrincs.review/findings/FND-193649/) |