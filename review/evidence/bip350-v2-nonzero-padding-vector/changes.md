# Changes and sources — Add witness v2 non-zero padding invalid vector to BIP 350

BIP 350 requires rejecting non-zero padding for every witness version, but its only invalid non-zero-padding row uses witness version 1. A decoder that skips the check only for version 2 passes all current vectors, so 16 distinct bc1z strings can map to the same 32-byte program. Adding one invalid version 2 row closes this gap.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0350.mediawiki` | Added an invalid witness version 2 address with non-zero padding in the 8-to-5 conversion and a valid Bech32m checksum. | [FND-393823](https://shrincs.review/findings/FND-393823/) |
| `bip-0360/ref-impl/python/p2mr.py` | Added a test that the new vector has a valid Bech32m checksum, has non-zero padding, and is rejected by the decoder, while the valid P2MR example still decodes. | [FND-393823](https://shrincs.review/findings/FND-393823/) |