# Changes and sources — Clarify P-521 Schnorr batch verification: independent weights, empty batch, error bound

The batch text does not require the random weights to be mutually independent, so a single reused weight lets invalid signatures cancel. It also has no lower bound on u, whereas the profile it adopts rejects empty batches. Its 'negligible probability' claim carries no number. Fix all three in the spec.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-p521-schnorr.md` | Require the batch weights to be drawn independently, and say that a seed-derived set of weights must also be mutually independent. | [FND-196274](https://shrincs.review/findings/FND-196274/) |
| `bip-p521-schnorr.md` | Reject an empty batch and verify a singleton directly, matching the adopted profile. | [FND-198619](https://shrincs.review/findings/FND-198619/) |
| `bip-p521-schnorr.md` | Replace "negligible" with a stated false-accept bound of at most 1/(n-1) for independent uniform weights. | [FND-191085](https://shrincs.review/findings/FND-191085/) |