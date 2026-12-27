# Changes and sources — Tidy P-521 Schnorr spec: zero e and s notes, stray length check, post-quantum warning

The draft explains why no vector has k = 0 but is silent on e = 0 and s = 0. Public key generation checks an undeclared input a, and the Motivation lacks the Shor and NIST IR 8547 note. Fix these in one documentation pass.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-p521-schnorr.md` | Dropped the leftover len(a) check from public key generation, since that algorithm takes only sk. | [FND-192498](https://shrincs.review/findings/FND-192498/) |
| `bip-p521-schnorr.md` | Documented that e = 0 and s = 0 are not special in verification, and that no test vector can contain a valid one. | [FND-189703](https://shrincs.review/findings/FND-189703/) · [FND-191758](https://shrincs.review/findings/FND-191758/) |
| `bip-p521-schnorr.md` | Added a not-post-quantum note to Motivation and Backward compatibility, matching the companion BIP. | [FND-196340](https://shrincs.review/findings/FND-196340/) |