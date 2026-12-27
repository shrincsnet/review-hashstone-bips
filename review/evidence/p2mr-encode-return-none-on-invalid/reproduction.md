# Reproduction — Make p2mr.py encode return None for out-of-range witver and witprog

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360/ref-impl/python/p2mr.py`

## Cited source locations

- `bip-0360/ref-impl/python/p2mr.py:227-278` (`convertbits returns None for value below 0 or above 255 at L235-236; decode checks that None at L255`) — FND-191324
- `bip-0360.mediawiki:195-205` (`P2MR address format: SegWit version 2, bech32m, bc1z prefix, 32-byte Merkle root program`) — FND-191324
- `bip-0360/ref-impl/python/p2mr.py:18-24` (`BECH32_CHARSET, the 32-character alphabet`) — FND-197039
- `bip-0360/ref-impl/python/p2mr.py:201-224` (`bech32_encode indexes BECH32_CHARSET[c] at L204; bech32_decode length cap L215-216 and checksum L221`) — FND-197039
- `bip-0360/ref-impl/python/p2mr.py:250-278` (`decode checks len at L256-257 and version at L258-259; encode builds data unchecked at L275 and retu`) — FND-197039

## Suggested fix for FND-191324

Check the convertbits result in encode and return None when it is
None, matching decode. A test with a witprog value of 256 and of
-1, expecting None, would pin the behaviour.

## Suggested fix for FND-197039

A range check on witver at the top of encode (for example 0 to 16) before the data list is built, returning None for other values.
