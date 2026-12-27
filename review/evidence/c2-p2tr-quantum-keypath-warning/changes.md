# Changes and sources — Warn that 0xc2 leaves in P2TR outputs remain exposed to quantum key-path spends

The BIP enables 0xc2 leaves in P2TR outputs and puts most of its vectors there, but it never says that a CRQC can recover the output key Q and bypass the leaf entirely. This PR adds an explicit Security warning that points post-quantum wallets to BIP 360 Pay-to-Merkle.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-tapscript-c2.md` | Added a Security bullet warning that 0xc2 leaves in P2TR outputs stay exposed to quantum key-path spends, and cross-referenced it from the applicability list and the test vector groups. | [FND-188651](https://shrincs.review/findings/FND-188651/) |