# Changes and sources — Add unencumbered-outputs rule and P2SH collision note to BIP 360

BIP 360 defines P2MR as a native version 2 32-byte output but omits BIP 341's sentence about other lengths and its collision footnote. Add both next to the output definition, with the 2^80 classical and about 2^53.3 quantum collision work figures for a 160-bit P2SH commitment.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360.mediawiki` | States explicitly, as BIP 341 does, that other-length and P2SH-wrapped version 2 outputs are unencumbered, and adds a footnote on the 160-bit P2SH collision-resistance limit. | [FND-187402](https://shrincs.review/findings/FND-187402/) |