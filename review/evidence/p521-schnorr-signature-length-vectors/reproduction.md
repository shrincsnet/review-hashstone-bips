# Reproduction — Add wrong-length signature vectors to the P-521 Schnorr test vectors

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-p521-schnorr.md`
- `bip-p521-schnorr/gen_vectors.py`
- `bip-p521-schnorr/test-vectors.csv`

## Cited source locations

- `bip-p521-schnorr/test-vectors.csv:18-22` (`rows 16 (131-byte signature) to 20 (133-byte signature)`) — FND-315806
- `bip-p521-schnorr.md:100-103` (`Verification steps 1 to 4: length test, decoding, s = int(sig[66:132]) and s < n`) — FND-315806
- `bip-p521-schnorr/reference.py:139-149` (`verify: length test at L140, s read from offset 66 to the end at L144`) — FND-315806
- `bip-p521-schnorr/gen_vectors.py:71-82` (`construction of the short row (L71) and the long row (L82)`) — FND-315806
- `bip-p521-schnorr/differential.py:29-57` (`mutate: no mutation changes the signature length`) — FND-315806
- `bip-tapscript-c2.md:203-213` (`signature check steps 5 and 6: the script fixes the P-521 signature length before verification`) — FND-315806

## Suggested fix for FND-315806

Add two invalid rows made from a valid one: *r*, a zero byte, then *s* (133 bytes); and *r*, then *s* without its leading zero byte (131 bytes). In all five valid rows *s* starts with a zero byte.
