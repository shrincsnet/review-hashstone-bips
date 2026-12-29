# Recorded evidence — Add long-script and first-pair grouping vectors to BIP 360 construction tests

Question: Should the BIP 360 construction vectors include leaf scripts of 252 and 253 bytes, and a three-leaf tree that pairs leaves 0 and 1?

## FND-315464 — BIP 360's vector files have no leaf script of 253 bytes or more, so they never test a three-byte script length

- Severity: **informational** · Reviews: 2
- Full record: [FND-315464](https://shrincs.review/findings/FND-315464/)

BIP 360 hashes a leaf as v, compact_size(size of s), s. Its three vector files hold 204 scripts of at most 69 bytes; the 16 P2MR rows of the leaf 0xc2 vectors reach 179. None has a script of 253 bytes or more, where the length takes three bytes.

### What is happening

This concerns the BIP 360 test vectors, not the SHRINCS scheme. No P2MR vector in this repository has a leaf script of 253 bytes or more. The three files under bip-0360/ref-impl/common/tests/data hold 204 scripts of 1, 7, 8, 34, 39 or 69 bytes. In bip-tapscript-c2/test-vectors.json the 16 witnesses that spend a version 2 output have scripts of at most 179 bytes; its 12 scripts of 253 bytes or more all spend Taproot outputs. The tests in p2mr.py read only the two construction files, so they never reach its code for the three-byte length.

### Why it matters

It is a coverage gap; the reference code is correct by reading. An implementation that writes the script length in one byte, or as a Script push opcode, reproduces every leaf hash, root and control block in the three BIP 360 files, yet computes a different leaf hash for a 253-byte script, so it would derive other addresses and reject valid spends.

## FND-316536 — Both alternative P2MR vectors repeat the same three-leaf grouping

- Severity: **informational** · Reviews: 2
- Full record: [FND-316536](https://shrincs.review/findings/FND-316536/)

Both BIP 360 files describe a different tree structure, but only the scripts change. All five three-leaf examples group leaves 1 and 2. A wallet that always groups the last two leaves can match every construction output and still miss a deposit when the first two belong together.

### What is happening

This concerns BIP 360 test data, separate from SHRINCS. In each file, both the complex and alternative examples pair leaves 1 and 2 first. Leaf 0 is alone on the other side. The scripts change, but the grouping stays the same.

### Why it matters

A wallet that restores three scripts in order and always pairs the last two can reproduce every construction example. When the original tree paired the first two, the wallet would scan for a different output.
