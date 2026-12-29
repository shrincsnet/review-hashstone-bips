# Changes and sources — Add wrong-length signature vectors to the P-521 Schnorr test vectors

The existing truncated and extended signature rows change s, so they fail even without a length check. A verifier that reads s as all bytes after the first 66 passes all 23 rows but would accept a 133-byte signature (r, 00, s) or a 131-byte one (r, s without its leading 00). This PR adds both as invalid rows.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-p521-schnorr/gen_vectors.py` | Derives two wrong-length invalid rows (133 and 131 bytes) from a valid signature. | [FND-315806](https://shrincs.review/findings/FND-315806/) |
| `bip-p521-schnorr/test-vectors.csv` | Adds rows 23 and 24, both expecting FALSE, for the inserted-zero and removed-zero signatures. | [FND-315806](https://shrincs.review/findings/FND-315806/) |
| `bip-p521-schnorr.md` | Updates the vector count to 25 and lists the two new invalid cases. | [FND-315806](https://shrincs.review/findings/FND-315806/) |