# Reproduction — Clarify key-type placement rule and P-521 witness-size wording in the c2 tapscript BIP

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-tapscript-c2.md`

## Cited source locations

- `bip-tapscript-c2.md:306-308` (`Rationale: Why is P-521 not also defined for leaf version 0xc0?`) — FND-311339
- `bip-tapscript-c2.md:150-163` (`Public key types table: 32 bytes secp256k1 (BIP340), key_version 0x00`) — FND-311339
- `bip-tapscript-c2.md:293-304` (`Rationale: cost of a second leaf version; secp256k1-only scripts can stay in 0xc0`) — FND-311339
- `bip-tapscript-c2.md:310-324` (`Rationale: selection by key length, SLH-DSA key lengths, unknown key types`) — FND-311339
- `bip-tapscript-c2.md:92-130` (`Specification: applies to leaf version 0xc2 only; 6,000-byte initial stack and push limits`) — FND-311339
- `bip-tapscript-c2.md:225-240` (`Signature message: key_version and tapleaf_hash over the leaf version`) — FND-311339
- `bip-tapscript-c2/test-vectors.json:85` (`Entry 83: c2/c4, leaf version 0xc4 succeeds unexecuted (P2TR)`) — FND-311339
- `src/script/interpreter.cpp:368-421` (`EvalChecksigTapscript: 32-byte keys BIP340 in both sigversions; 48- and 66-byte keys only in TAPSCRI`) — FND-311339
- `src/script/interpreter.cpp:2130-2147` (`ExecuteTapleaf: 0xc0, 0xc2 under its flag, other leaf versions discouraged or successful`) — FND-311339
- `bip-tapscript-c2.md:63-80` (`Design: BIP342 plus differences; 2-of-3 across three schemes in one leaf`) — FND-311339
- `bip-tapscript-c2.md:158-344` — FND-306722

## Suggested fix for FND-311339

Say in lines 306-308 that the rule concerns the key types this document adds, state that 32-byte keys mean the same in 0xc0 and 0xc2, name the leaf version wallets should use for secp256k1-only scripts, and say whether a later leaf version should keep the 32-, 48- and 66-byte types.

## Suggested fix for FND-306722

Describe 201 as the contribution of the signature with its length, the key push and the opcode. Add that the full witness can grow further when the script length or witness item count needs a wider CompactSize encoding.
