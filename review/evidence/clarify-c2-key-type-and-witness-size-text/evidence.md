# Recorded evidence — Clarify key-type placement rule and P-521 witness-size wording in the c2 tapscript BIP

Question: Should the BIP's text on key-type placement and the 201-byte P-521 check cost be reworded to match behaviour on a real node?

## FND-311339 — "One place for each key type" is the stated rule, yet 32-byte secp256k1 keys are standard in 0xc0 and 0xc2

- Severity: **informational** · Reviews: 2
- Full record: [FND-311339](https://shrincs.review/findings/FND-311339/)

bip-tapscript-c2.md lines 306-308 keep P-521 out of 0xc0 so each key type has one place and wallets need not choose, yet 32-byte secp256k1 keys are defined in 0xc0 and 0xc2. On a node built at 50004e9d both leaves of one secp256k1 script pass testmempoolaccept and are mined, with distinct outputs.

### What is happening

The rule holds for the key types the draft adds, not for secp256k1. A script whose keys are all 32 bytes is valid in either leaf version, and the reference node's relay policy accepts both. The two leaves have different tapleaf hashes, so the same keys and script give two different outputs, and the draft names no default. A later leaf version gets two opposite precedents.

### Why it matters

No validity result changes. A wallet or descriptor author who trusts lines 306-308 can assume one leaf version per key type and derive a different address than another implementation of the same secp256k1 policy. Authors of a later leaf version with a larger element limit, as SLH-DSA needs, get no consistent guidance on keeping the 32-, 48- and 66-byte types.

## FND-306722 — P-521 checks add 203 witness bytes when CompactSize prefixes widen despite the 201-byte rationale

- Severity: **informational** · Reviews: 3
- Full record: [FND-306722](https://shrincs.review/findings/FND-306722/)

In Hashstone tapscript, moving from three to four distinct P-521 checks grows the script from 204 to 272 bytes. Its length prefix grows by two bytes, so the budget rises by 203 while the charge rises by 201.

### What is happening

The Hashstone tapscript draft overlooks a change in the script length prefix. Three key pushes with their check opcodes occupy 204 bytes. Four occupy 272 bytes. The prefix grows from one byte to three, so the fourth check adds 203 bytes including its signature.

### Why it matters

A test that predicts the remaining budget by adding 201 bytes per check will miss two units at this boundary. The extra bytes increase the budget. Each distinct check still covers its own charge, so this example needs no padding.
