# Changes and sources — Clarify key-type placement rule and P-521 witness-size wording in the c2 tapscript BIP

The BIP says each key type has one place, but 32-byte secp256k1 keys are defined in both 0xc0 and 0xc2 and the same script is mined in either. The 201-byte figure is the per-check contribution, and the full witness can grow by 203 when CompactSize prefixes widen. Both passages need rewording.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-tapscript-c2.md` | Scope the one-place-per-key-type rule to the key types this document adds, state that 32-byte keys mean the same in 0xc0 and 0xc2, and name 0xc0 for secp256k1-only scripts. | [FND-311339](https://shrincs.review/findings/FND-311339/) |
| `bip-tapscript-c2.md` | Describe 201 as the per-check contribution of signature, key push and opcode, and note that wider CompactSize prefixes can add more to the total witness. | [FND-306722](https://shrincs.review/findings/FND-306722/) |