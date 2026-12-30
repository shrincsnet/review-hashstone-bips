# Changes and sources — Clarify that TapBranch hashes are sorted in the BIP 360 Merkle root listing

The BIP 360 listing adapted from BIP 341 omits the note that child hashes are sorted before hashing, although the later construction text does sort them. Joining children in the written order gives a different root for 9 of 11 multi-leaf construction vectors. Adding one sentence that points to the sorting rule removes the ambiguity.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360.mediawiki` | Added a sentence after the Merkle root listing stating that TapBranch child hashes are sorted (smaller first) before hashing, and pointing to the Script Validation rule. | [FND-327766](https://shrincs.review/findings/FND-327766/) |