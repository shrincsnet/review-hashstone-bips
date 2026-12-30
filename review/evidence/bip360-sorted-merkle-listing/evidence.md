# Recorded evidence — Clarify that TapBranch hashes are sorted in the BIP 360 Merkle root listing

Question: Should the BIP 360 Merkle root listing state that the two child hashes in each TapBranch are sorted (smaller first) before hashing, as BIP 341's caption does?

## FND-327766 — BIP 360's Merkle root listing does not say that the two hashes in each TapBranch are sorted first

- Severity: **informational** · Reviews: 2
- Full record: [FND-327766](https://shrincs.review/findings/FND-327766/)

BIP 360 lines 133-138 adapt BIP 341's five-leaf listing without the caption's note that the smaller hash goes first. Lines 234-236 do sort, as in BIP 341. Joining children in written order, as the listing does, gives a different root for 9 of 11 multi-leaf construction vectors.

### What is happening

This concerns BIP 360, not SHRINCS. The listing does not mention sorting, and neither do the paragraphs or the
diagram beside it. BIP 341 has a matching example at lines 242-248. Its diagram gives sample hash values, and its
caption at line 234 explains that E is hashed before CD because it is smaller. BIP 360 gives neither, so nothing in
the example shows that the order depends on the values.

### Why it matters

The validation rule is correct and matches BIP 341, so only a reader who builds from the listing is affected. Joining
children in written order gives a different root for 9 of the 11 multi-leaf construction test vectors. If a pair on a leaf's path was
joined larger-first, that leaf is permanently unspendable. Two signers using the same unsorted code would
agree on the address and learn this only when spending. Checking against the published vectors catches the mistake.
