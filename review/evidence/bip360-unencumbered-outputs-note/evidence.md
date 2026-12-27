# Recorded evidence — Add unencumbered-outputs rule and P2SH collision note to BIP 360

Question: Should BIP 360 state, as BIP 341 does, that outputs of other lengths and P2SH-wrapped outputs remain unencumbered, and document the P2SH collision-resistance limit?

## FND-187402 — BIP 360 omits BIP 341's unencumbered-outputs sentence and P2SH collision warning

- Severity: **informational** · Reviews: 3
- Full record: [FND-187402](https://shrincs.review/findings/FND-187402/)

BIP 360 defines P2MR as a native version 2 32-byte output but omits BIP 341's explicit rule that other lengths and P2SH-wrapped outputs remain unencumbered and its 80-bit collision footnote; a 160-bit P2SH commitment gives 2^80 classical and about 2^53.3 quantum collision work.

### What is happening

This finding is about the BIP 360 specification text for P2MR, not SHRINCS itself. It is a documentation gap, not a consensus mismatch: the node applies P2MR only to native version 2 32-byte programs with no P2SH wrapper. BIP 360 leaves wrapped and other-length cases to inference from "native" and BIP 141, and omits that a 160-bit P2SH commitment gives 2^80 classical and about 2^53.3 quantum collision work, below P2MR's 128-bit target.

### Why it matters

Implementers read BIP 360 directly. P2SH-wrapped and non-32-byte version 2 programs do not follow P2MR spending rules; assuming wrapping works could accept invalid spends. Restating the exclusion and collision rationale makes the boundary explicit for a quantum-resistant construction.
