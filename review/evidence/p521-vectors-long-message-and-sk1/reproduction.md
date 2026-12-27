# Reproduction — Add long-message and sk = 1 P-521 Schnorr test vectors

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-p521-schnorr/differential.py`
- `bip-p521-schnorr/gen_vectors.py`

## Cited source locations

- `bip-p521-schnorr.md:53-56` (`u64, frame and expand; an empty part contributes eight zero bytes`) — FND-195165
- `bip-p521-schnorr/test-vectors.csv:1-24` (`the 23 vectors; messages of 0, 1, 32 and 100 bytes, none over 255`) — FND-195165
- `bip-p521-schnorr/gen_vectors.py:38-44` (`the five valid messages, including empty and 100-byte`) — FND-195165
- `bip-p521-schnorr/differential.py:60-72` (`differential message lengths 0, 1, 32 and 77 bytes`) — FND-195165
- `src/test/data/p521_schnorr_vectors.json:1-21` (`the 19-row JSON copy; messages of 0, 1, 32 and 100 bytes`) — FND-195165
- `bip-p521-schnorr/gen_vectors.py:38-44` (`cases`) — FND-191216
- `bip-p521-schnorr/test-vectors.csv:2-6` — FND-191216
- `bip-p521-schnorr/reference.py:115-119` (`pubkey_gen`) — FND-191216

## Suggested fix for FND-195165

Add one valid vector with a message over 255 bytes, for example 6,000
bytes, or add such a length to the differential script, so the second
length byte is exercised.

## Suggested fix for FND-191216

Add a valid case with secret key 1 (for example, zero aux
and a 32-byte zero message) to gen_vectors.py and regenerate
test-vectors.csv.
