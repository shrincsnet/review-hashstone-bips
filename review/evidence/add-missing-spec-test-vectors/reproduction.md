# Reproduction — Add missing negative and edge-case test vectors for BIP 360 and P-521 Schnorr

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-p521-schnorr/gen_vectors.py`
- `bip-p521-schnorr/test-vectors.csv`

## Cited source locations

- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:4-1455` — FND-322649
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:1456-1612` — FND-322649
- `bip-0360.mediawiki:224-239` — FND-322649
- `bip-p521-schnorr.md:93-108` — FND-333997
- `bip-p521-schnorr.md:54-57` — FND-333997
- `bip-p521-schnorr/test-vectors.csv:2-24` — FND-333997
- `bip-p521-schnorr/gen_vectors.py:52-84` — FND-333997
- `bip-p521-schnorr/differential.py:29-82` — FND-333997
- `bip-p521-schnorr/reference.py:139-149` — FND-333997
- `p521/src/p521_impl.h:431-446` — FND-333997
- `p521/src/p521_impl.h:457-471` — FND-333997
- `p521/src/p521_impl.h:844-892` — FND-333997
- `p521/src/modules/schnorrsig/main_impl.h:98-125` — FND-333997
- `p521/src/test_verify.c:238-273` — FND-333997

## Suggested fix for FND-322649

Add a successful spend with three elements. Use the two bytes 50 aa as the argument, a script that tests equality with those bytes, and a matching control block starting with 0xc1. Expect no annex and a true result. Compare with the same spend using an argument starting with 0x51, which should fail the equality test.

## Suggested fix for FND-333997

Add a negative row in test-vectors.csv, generated in gen_vectors.py, keeping r fixed and replacing s with n - s, expecting FALSE.
