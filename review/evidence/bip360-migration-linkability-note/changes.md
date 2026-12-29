# Changes and sources — Document P2TR-to-P2MR linkability in BIP 360 migration text

A P2MR output is OP_2 plus the Merkle root r. An observer who knows the internal key H can recompute Q = H + H_TapTweak(H||r)G and link the P2MR output to the earlier P2TR output. The migration text does not mention this. This PR adds a short note on the linkage and the fresh-leaf-material recommendation.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360.mediawiki` | Explain in the privacy trade-off paragraph that a P2MR output (the Merkle root) can be matched to an earlier P2TR output over a known internal key. | [FND-318134](https://shrincs.review/findings/FND-318134/) |
| `bip-0360.mediawiki` | Add a migration caveat to the Security section recommending fresh leaf material when unlinkability matters. | [FND-318134](https://shrincs.review/findings/FND-318134/) |