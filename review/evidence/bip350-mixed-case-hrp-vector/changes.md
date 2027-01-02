# Changes and sources — Add mixed-case HRP invalid test vector for 32-byte v2 addresses in BIP 350

BIP 350 rejects mixed-case addresses, but its only mixed-case vector keeps the HRP lowercase and mixes case in the data part. A decoder that lowercases the HRP and checks only data-part case passes all existing vectors yet wrongly accepts a mixed-case-HRP address. Adding one invalid vector closes this gap.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0350.mediawiki` | Added an invalid vector whose HRP is mixed case while the data part is uniform case, so decoders that only check case in the data part are caught. | [FND-378623](https://shrincs.review/findings/FND-378623/) |
| `bip-0360/ref-impl/python/p2mr.py` | Added a check that the reference decoder rejects the mixed-case HRP address and accepts its lowercase form. | [FND-378623](https://shrincs.review/findings/FND-378623/) |