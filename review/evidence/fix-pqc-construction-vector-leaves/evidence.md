# Recorded evidence — Replace OP_SUCCESS127 leaf endings in P2MR pqc construction vectors

Question: Should the 11 keyed leaves in p2mr_pqc_construction.json end in a real signature check instead of 0x7f, which BIP 342 treats as OP_SUCCESS and which anyone can spend?

## FND-309230 — The pqc P2MR construction vectors end all 11 keyed leaves in 0x7f, which BIP 342 runs as OP_SUCCESS

- Severity: **medium** · Reviews: 3
- Full record: [FND-309230](https://shrincs.review/findings/FND-309230/)

In p2mr_pqc_construction.json every leaf that carries a priv_key is a version 0xc0 script ending in 0x7f (OP_SUCCESS127 under BIP 342). Each output the file builds spends with an empty stack: no signature, preimage or CSV wait. A Hashstone node mined all 11 such spends; the OP_CHECKSIG twins fail.

### What is happening

This concerns the BIP 360 test vectors in the Hashstone BIP drafts, not SHRINCS itself. In p2mr_pqc_construction.json, all 11 leaves that come with a priv_key are version 0xc0 scripts ending in 0x7f, written "OP_SUBSTR" in their asm. By the rule above, each of these outputs is spent with an empty stack: no signature, no preimage and no wait. The lightning-contract leaves are described as Alice taking the money "after waiting 1 day" and Bob "by revealing the preimage_hash" (lines 89 and 97), yet neither condition is checked. The matching leaves in p2mr_construction.json end in OP_CHECKSIG and do check them.

### Why it matters

The file presents these leaves as post-quantum examples with keys and spending conditions. An author who copies one builds an output that any miner can take. A node built from the Hashstone code mined all 11 empty-witness spends; only its mempool policy refused them.
