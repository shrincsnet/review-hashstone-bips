# Recorded evidence — Warn that 0xc2 leaves in P2TR outputs remain exposed to quantum key-path spends

Question: Should the tapscript-c2 Security section state that 0xc2 SHRINCS leaves inside BIP 341 P2TR outputs do not protect against a quantum attacker spending via the key path?

## FND-188651 — bip-tapscript-c2 enables 0xc2 SHRINCS leaves in P2TR without warning of CRQC key-path bypass

- Severity: **medium** · Reviews: 4
- Full record: [FND-188651](https://shrincs.review/findings/FND-188651/)

bip-tapscript-c2.md enables 0xc2 SHRINCS leaves in BIP 341 P2TR outputs and puts 134/200 vectors in P2TR, yet its Security section omits any warning that a CRQC can recover the P2TR output key Q and spend via key path without touching the 0xc2 leaf.

### What is happening

Enabling post-quantum SHRINCS keys inside Pay-to-Taproot leaves without warning leaves wallets unaware that Pay-to-Taproot outputs always expose an elliptic-curve output key spendable via the key path, bypassing the script tree.

### Why it matters

Every Pay-to-Taproot output exposes a 32-byte secp256k1 output key Q on-chain. A quantum computer running Shor's algorithm can recover Q's private key directly from the output — even with a nothing-up-my-sleeve internal key — and spend via key path without touching the 0xc2 SHRINCS leaf. Wallets adding SHRINCS leaves under Pay-to-Taproot gain zero post-quantum protection.
