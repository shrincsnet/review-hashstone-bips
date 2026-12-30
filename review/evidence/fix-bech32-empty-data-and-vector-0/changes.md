# Changes and sources — Fix bech32 empty-data handling in p2mr.py and correct contradictory construction test vector

The reference implementation's bech32 checksum function raises ValueError on empty data. Empty data is valid in bech32, so 8 of the 14 cited BIP-173/350 vectors fail to encode or round-trip. Separately, Vector 0 in p2mr_construction.json specifies both an expected error and a tweaked scriptPubKey, which contradict each other. This PR removes the empty-data guard and fixes the vector so that it carries an error only.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360/ref-impl/python/p2mr.py` | Removed the empty-data rejection in bech32_create_checksum so valid empty-data strings can be re-encoded. | [FND-340120](https://shrincs.review/findings/FND-340120/) |
| `bip-0360/ref-impl/python/p2mr.py` | Added a bech32/bech32m round-trip test over BIP-173/350 vectors and an assertion that error vectors carry no scriptPubKey. | [FND-340120](https://shrincs.review/findings/FND-340120/) |
| `bip-0360/ref-impl/common/tests/data/p2mr_construction.json` | Set scriptPubKey to null in Vector 0 so it no longer contradicts its expected error. | [FND-340120](https://shrincs.review/findings/FND-340120/) |