# Changes and sources — Add missing negative and edge-case test vectors for BIP 360 and P-521 Schnorr

Neither vector set currently distinguishes a correct implementation from a plausible incorrect one. The BIP 360 vectors never start an initial witness item with 0x50, and the P-521 Schnorr vectors never replace s with n-s. Adding one vector for each closes both gaps.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-p521-schnorr/gen_vectors.py` | Generate a new invalid row that keeps r from a valid signature and replaces s with n - s, so the generator asserts it is rejected. | [FND-333997](https://shrincs.review/findings/FND-333997/) |
| `bip-p521-schnorr/test-vectors.csv` | Append row 23 (r unchanged, s = n - s of valid vector 1, expected FALSE) without touching the original 23 rows. | [FND-333997](https://shrincs.review/findings/FND-333997/) |