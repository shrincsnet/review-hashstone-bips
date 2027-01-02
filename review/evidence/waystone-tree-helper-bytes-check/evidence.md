# Recorded evidence — Add leaf-script bytes check to Waystone taproot_tree_helper

Question: Should the taproot_tree_helper in bip-waystone.md assert that the leaf script is a bytes object, as the test framework helper does, before serializing it?

## FND-397300 — Waystone helper omits the leaf-script bytes check its test-framework sibling makes

- Severity: **low** · Reviews: 2
- Full record: [FND-397300](https://shrincs.review/findings/FND-397300/)

bip-waystone.md taproot_tree_helper passes script to ser_script without the test framework's isinstance(script, bytes) check; lists fail late with TypeError, and a non-byte buffer view hashes with a mismatched CompactSize prefix. Pinned CScript is unaffected.

### What is happening

This is about the non-consensus Python helpers, not consensus rules. The Waystone helper omits the test framework's bytes check before passing the script to ser_script. A list of integers or a string passes entry and fails late with TypeError in a normal serializer. A non-byte buffer view whose length counts elements rather than bytes is accepted and hashed with a CompactSize prefix that disagrees with the concatenated bytes. Pinned CScript is a bytes subclass with no __bytes__ or __len__ override and behaves correctly.

### Why it matters

A wallet copying the helper with a standard serializer can compute a wrong TapLeaf hash for a non-byte script buffer, and gets a late TypeError for a list or string rather than rejection at the helper boundary. Ordinary bytes callers and consensus validation are unaffected; the test framework's equivalent helper already rejects these inputs.
