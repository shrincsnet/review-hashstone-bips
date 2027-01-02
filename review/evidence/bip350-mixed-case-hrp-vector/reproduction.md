# Reproduction — Add mixed-case HRP invalid test vector for 32-byte v2 addresses in BIP 350

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0350.mediawiki`
- `bip-0360/ref-impl/python/p2mr.py`

## Cited source locations

- `bip-0350.mediawiki:65-118` — FND-378623
- `bip-0350.mediawiki:149-151` — FND-378623
- `bip-0350.mediawiki:195-210` — FND-378623
- `bip-waystone.md:166-178` — FND-378623
- `bip-0360/ref-impl/python/p2mr.py:207-269` — FND-378623
- `src/key_io.cpp:20-21` — FND-378623
- `src/key_io.cpp:132-204` — FND-378623
- `src/test/script_standard_tests.cpp:304-318` — FND-378623
- `src/test/p2mr_tests.cpp:234-253` — FND-378623

## Suggested fix for FND-378623

Add an invalid vector with a mixed-case HRP and uniform-case data part for a version-2 address with a 32-byte program, labelled mixed case.
