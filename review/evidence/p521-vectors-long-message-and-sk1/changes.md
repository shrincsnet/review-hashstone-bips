# Changes and sources — Add long-message and sk = 1 P-521 Schnorr test vectors

No vector has a message over 255 bytes, so an implementation that encodes the length in one byte passes everything. No vector uses sk = 1 (pubkey = G). Add both cases and regenerate the CSV.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-p521-schnorr/gen_vectors.py` | Adds a valid secret-key-1 case and a 6,000-byte-message case so the generator-key edge and the second length byte get published vectors. | [FND-191216](https://shrincs.review/findings/FND-191216/) · [FND-195165](https://shrincs.review/findings/FND-195165/) |
| `bip-p521-schnorr/differential.py` | Adds a 300-byte message length so differential runs cover framed lengths above 255. | [FND-195165](https://shrincs.review/findings/FND-195165/) |