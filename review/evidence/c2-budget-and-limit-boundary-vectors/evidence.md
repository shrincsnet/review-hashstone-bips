# Recorded evidence — Add 0xc2 vectors pinning budget charging rules, boundary signatures, and script size limits

Question: Should the 0xc2 vector set pin the exact signature-budget charging rules and the 10,000-byte script size limit?

## FND-196388 — No 0xc2 vector or deterministic test uses a one-byte signature at the 160 or 750 budget boundary

- Severity: **informational** · Reviews: 4
- Full record: [FND-196388](https://shrincs.review/findings/FND-196388/)

Neither 0xc2 vector file (200 and 168 rows) nor the pinned functional or unit tests checks a one-byte signature against a 48-byte SHRINCS key at budget 160 or 750. The nearest indicator rows use 100-byte signatures at budget 397, and the exact-threshold rows use full-size signatures.

### What is happening

No row of the two 0xc2 vector files and no pinned test uses a one-byte signature against a 48-byte key, at budget 160, 750 or anywhere else. Nearest coverage uses 100-byte signatures at budget 397 (row 36; `feature_tapscript_c2.py` L401-402); the exact 1,610 / 1,609 and 6,650 / 6,649 rows use full-size signatures, and the drain leaf's one-byte `b"\x01"` is checked against a 33-byte unknown key at 50 weight (L256).

### Why it matters

The charge order and size failure are specified and pinned at 100 bytes and at the exact thresholds with full-size signatures; no current implementation is known to be wrong. An implementation that tests length before charging, or charges a one-byte signature differently, would pass the corpus. Only implementers and reviewers are affected.

## FND-196745 — No bip-tapscript-c2 vector has a leaf script over 10,000 bytes

- Severity: **informational** · Reviews: 3
- Full record: [FND-196745](https://shrincs.review/findings/FND-196745/)

bip-tapscript-c2/test-vectors.json has no valid leaf script above 10,000 bytes (max 6,010, row 68). One valid row (39, c2/mix_stateless) runs 237 non-push opcodes, so that limit is exercised; an implementation copying only MAX_SCRIPT_SIZE still passes all 200 while rejecting BIP-allowed spends.

### What is happening

No valid spend has a leaf script over 10,000 bytes; the longest is 6,010 (row 68). Row 39 (c2/mix_stateless) is valid with a 286-byte script and 237 non-push opcodes, so the opcode exemption is exercised. No row exercises the script-size exemption: a verifier that keeps only MAX_SCRIPT_SIZE passes all 200 rows and rejects a valid c2 script over 10,000 bytes.

### Why it matters

A c2 leaf script is a witness item paid in block weight. A verifier copying the legacy 10,000-byte check would pass every published vector yet reject a valid spend the BIP allows, silently disagreeing with the reference.

## FND-196958 — bip-tapscript-c2 test-vectors.json leaves the leaf 0xc2 charging rules unpinned

- Severity: **informational** · Reviews: 3
- Full record: [FND-196958](https://shrincs.review/findings/FND-196958/)

All 200 entries of bip-tapscript-c2/test-vectors.json at bitcoin-hashstone/bips 621d3bb8 keep their recorded result if a 32-byte key costs 49 or 51, OP_CHECKSIGADD costs nothing, or an empty signature is charged on a 32-, 48- or unknown-size key; margins are 105, 56, 957, 298 and 299.

### What is happening

This is about the leaf 0xc2 test vectors in the bitcoin-hashstone draft, not about SHRINCS itself. test-vectors.json holds 200 spends; replaying each under those rules gives the recorded result every time, yet the four rules below are pinned by none of them. All 200 keep their recorded result if a 32-byte key costs 49 or 51, if OP_CHECKSIGADD costs nothing, or if an empty signature is charged on a 32-byte, 48-byte or unknown-size key. The seven spends that hit the budget limit use other keys and opcodes.

### Why it matters

No node behaves wrongly today. An implementation that mischarged one of these rules would pass all 200 vectors and then disagree with other nodes on a spend whose budget is nearly used up.
