# Recorded evidence — Fix bech32 empty-data handling in p2mr.py and correct contradictory construction test vector

Question: Should bech32_create_checksum accept empty data so the reference implementation round-trips all BIP-173/350 test vectors, and should construction Vector 0 stop pairing an expected error with a scriptPubKey?

## FND-340120 — hashstone-bips p2mr.py bech32_encode fails 8/14 BIP-173/350 vectors and masks contradictory error vector

- Severity: **low** · Reviews: 2
- Full record: [FND-340120](https://shrincs.review/findings/FND-340120/)

In bitcoin-hashstone/bips 621d3bb8e3cc, p2mr.py bech32_create_checksum raises ValueError on empty data (failing 8/14 cited BIP-173/350 vectors and decode round-trips), and p2mr_construction.json Vector 0 pairs expected.error with a tweaked scriptPubKey.

### What is happening

`bech32_create_checksum` (lines 193–194) raises `ValueError` whenever `data` is empty, whereas `bech32_decode` (lines 207–225) accepts valid empty-data strings such as `A12UEL5L` and `A1LQFN3A`, returning `data == []`. Calling `bech32_encode` on the decoded tuple crashes on 8 of the 14 official valid BIP-0173/BIP-0350 vectors in `sipa/bech32`. Separately, `p2mr_construction.json` Vector 0 (lines 4–20) sets both `expected.error` and a key-tweaked `expected.scriptPubKey` (`522053a1...`), masked because `p2mr.py` lines 352–356 omit asserting `v["script_pubkey"] is None`.

### Why it matters

SegWit `encode` always prepends `witver`, so P2MR address generation is unaffected. However, downstream callers reusing `bech32_encode` for general BIP-0173/BIP-0350 payloads fail on valid empty-data strings, and strict JSON vector runners checking `expected.scriptPubKey` against `expected.error` face a self-contradictory fixture.
