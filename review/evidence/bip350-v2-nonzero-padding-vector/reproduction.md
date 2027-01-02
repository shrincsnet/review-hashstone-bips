# Reproduction — Add witness v2 non-zero padding invalid vector to BIP 350

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0350.mediawiki`
- `bip-0360/ref-impl/python/p2mr.py`

## Cited source locations

- `bip-0350.mediawiki:38-118` — FND-393823
- `bip-0350.mediawiki:153-211` — FND-393823
- `bip-0360.mediawiki:191-203` — FND-393823
- `bip-0360/ref-impl/python/p2mr.py:162-278` — FND-393823
- `src/key_io.cpp:132-204` — FND-393823
- `src/test/script_standard_tests.cpp:304-318` — FND-393823
- `src/test/p2mr_tests.cpp:234-253` — FND-393823

## Suggested fix for FND-393823

Add an invalid witness version 2 row with a 32-byte program whose final five-bit symbol has non-zero low padding bits and a valid Bech32m checksum, labelled as non-zero padding in 8-to-5 conversion.
