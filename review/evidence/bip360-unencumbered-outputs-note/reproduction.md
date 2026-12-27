# Reproduction — Add unencumbered-outputs rule and P2SH collision note to BIP 360

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360.mediawiki`

## Cited source locations

- `bip-0360.mediawiki:219-254` (`BIP 360 script validation definition and Compatibility with BIP 141`) — FND-187402
- `src/script/interpreter.cpp:2222-2260` (`P2MR branch requires native !is_p2sh 32-byte v2 program`) — FND-187402

## Suggested fix for FND-187402

Add BIP 341's unencumbered-outputs sentence beside the L221 definition, and add the footnote: only native version 2 32-byte outputs are P2MR; P2SH wrapping uses a 160-bit hash, giving 2^80 classical and about 2^53.3 quantum collision work (2^64 with classical memory), below the 128-bit goal. No code change is requested.
