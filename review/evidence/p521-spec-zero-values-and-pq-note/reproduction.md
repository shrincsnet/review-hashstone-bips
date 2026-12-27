# Reproduction — Tidy P-521 Schnorr spec: zero e and s notes, stray length check, post-quantum warning

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-p521-schnorr.md`

## Cited source locations

- `bip-p521-schnorr.md:29` (`Motivation: P-521 discrete logarithm costs about 2^260`) — FND-189703
- `bip-p521-schnorr.md:56-57` (`expand and hash_to_scalar (mod n, zero included)`) — FND-189703
- `bip-p521-schnorr.md:78-91` (`Default signing: k = 0 fails at L81, challenge at L83`) — FND-189703
- `bip-p521-schnorr.md:100-118` (`Verification (challenge L104, equation L105) and Batch verification`) — FND-189703
- `bip-p521-schnorr.md:139` (`Rationale: no retry branch that no test vector could reach`) — FND-189703
- `bip-p521-schnorr.md:153-178` (`Test vectors: zero-nonce note at L158, no zero-challenge note`) — FND-189703
- `bip-p521-schnorr/reference.py:32-54` (`point_add and point_mul (zero scalar gives None)`) — FND-189703
- `bip-p521-schnorr/reference.py:106-149` (`hash_to_scalar, challenge, sign (k == 0 check only), verify`) — FND-189703
- `bip-p521-schnorr/test-vectors.csv:1-24` (`23 vectors, every challenge nonzero`) — FND-189703
- `bip-p521-schnorr/differential.py:29-83` (`random signatures and mutations; challenge never forced`) — FND-189703
- `test/functional/test_framework/p521.py:110-153` (`copy of reference.py: hash_to_scalar, challenge, sign, verify`) — FND-189703
- `src/test/data/p521_schnorr_vectors.json` (`19 node vectors, every challenge nonzero`) — FND-189703
- `src/script/p521.cpp:23-33` (`P521Verify`) — FND-189703
- `src/script/interpreter.cpp:1883-1903` (`CheckP521Signature`) — FND-189703
- `src/secp521r1/p521/src/modules/schnorrsig/main_impl.h:104-131` (`vendored secp521r1_schnorrsig_verify (no e check)`) — FND-189703
- `src/secp521r1/p521/src/p521_impl.h:912-960` (`vendored p521_schnorr_challenge and p521_schnorr_verify_equation (e = 0 fallback)`) — FND-189703
- `src/secp521r1/p521/src/scalar_impl.h:176-207` (`vendored p521_scalar_set_b66_wide (exact reduction mod n)`) — FND-189703
- `src/secp521r1/p521/src/ecmult.h:14-15` (`vendored p521_ecmult: r = na*a + ng*G`) — FND-189703
- `bip-p521-schnorr.md:100-108` (`verification scalar range and equation`) — FND-191758
- `bip-p521-schnorr.md:153-178` (`test vector notes: k=0 note and s=0 invalid bullet`) — FND-191758
- `bip-p521-schnorr/reference.py:139-149` (`verify rejects only s >= N`) — FND-191758
- `p521/include/secp521r1_schnorrsig.h:11-34` (`public header 132-byte signature, no s range statement`) — FND-191758
- `p521/src/modules/schnorrsig/main_impl.h:261-264` (`internal comment 0 <= s < n including s == 0`) — FND-191758
- `bip-p521-schnorr.md:60-80` — FND-192498
- `bip-p521-schnorr.md:93-118` — FND-192498
- `bip-p521-schnorr.md:11-40` — FND-196340
- `bip-p521-schnorr.md:120-152` — FND-196340
- `bip-tapscript-c2.md:39-41` — FND-196340
- `bip-0360.mediawiki:39-41` — FND-196340

## Suggested fix for FND-189703

State, after Verification and in the vector list, that e = 0 is not special, that step 6 then requires s*G = R, that it occurs with probability about 2^-521, and that no vector can exercise it.

## Suggested fix for FND-191758

Add a sentence next to `s = 0` mirroring the nonce note, or state in the verification step that zero scalar is accepted when the equation holds; optionally state `0 <= s < n` in the public header documentation.

## Suggested fix for FND-192498

Remove the clause checking len(a) not equal to 32 from line 64 of bip-p521-schnorr.md so Public key generation step 1 checks only len(sk) and the range of d.

## Suggested fix for FND-196340

Add a short note in Motivation and Backward compatibility stating that the scheme is not post-quantum, that Shor's algorithm solves the P-521 discrete logarithm in polynomial time, and that use of P-521 alone is outside the NIST IR 8547 hybrid exception.
