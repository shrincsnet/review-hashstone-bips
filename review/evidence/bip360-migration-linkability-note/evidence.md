# Recorded evidence — Document P2TR-to-P2MR linkability in BIP 360 migration text

Question: Should BIP 360 state that a P2MR output (the Merkle root itself) can be matched to an earlier P2TR output over a published internal key, and that migration should use fresh leaf material?

## FND-318134 — BIP 360's migration advice omits that a P2MR output's Merkle root links it to a P2TR output

- Severity: **informational** · Reviews: 2
- Full record: [FND-318134](https://shrincs.review/findings/FND-318134/)

BIP 360 says script trees can be migrated from P2TR to P2MR. A P2MR output is OP_2 plus the Merkle root r, so an observer recomputes Q = H + H_TapTweak(H||r)G for a published internal key H and matches the earlier P2TR output. The migration text states no such link.

### What is happening

A P2MR output publishes its tree's Merkle root r at creation; a P2TR output publishes only a
tweaked key Q = H + H_TapTweak(H || r)G over its internal key H. Migrating the same tree r,
with a published nothing-up-my-sleeve internal key H, an observer reads r from the new
output, recomputes Q, and matches the earlier P2TR output, which was unlinkable before. The
migration text does not say keeping r preserves the link.

### Why it matters

The trade-off paragraph covers only what a spend reveals, so a wallet following the
migration paragraph is not told that its new output is the old tree's public hash and a
lookup key to it. Observers gain one join between addresses they would otherwise see as
unrelated, repeated for every reused tree.
