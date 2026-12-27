# Reproduction — Add P-521 Schnorr vectors and tests for point cancellation and x = P-1

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-p521-schnorr/reference.py`

## Cited source locations

- `bip-p521-schnorr/reference.py:32-45` (`point_add: x1 == x2 and (y1 + y2) % P == 0 at L38-40`) — FND-187117
- `bip-p521-schnorr/reference.py:139-149` (`verify: point_add(r, point_mul(pk, e)) at L149`) — FND-187117
- `bip-p521-schnorr/test-vectors.csv:1-24` (`header and 23 rows: 5 valid (rows 0-4) and 18 negative`) — FND-187117
- `bip-p521-schnorr/differential.py:29-57` (`mutate: nine input mutation kinds, no reference.py mutation`) — FND-187117
- `bip-p521-schnorr/gen_vectors.py:38-84` (`five valid rows and eighteen negative rows generated from five keys`) — FND-187117
- `bip-p521-schnorr/test-vectors.csv:1-24` (`23 rows: no public key or R with x = P - 1; reject-side x = P at L9 (row 7), L15 (row 13), L23 (row `) — FND-187281
- `bip-p521-schnorr/reference.py:75-91` (`decode_point: 0x7E mask at L77, x >= P check at L81-82, square test at L83-86`) — FND-187281
- `bip-p521-schnorr/gen_vectors.py:61-84` (`Generated field-boundary rows: x = P at L61, L67, L83; no x = P - 1 or x = P + 1 row`) — FND-187281
- `bip-p521-schnorr/differential.py:45-52` (`Mutation choices include P - 1 for R (L46) and public key (L51), sampled randomly`) — FND-187281

## Suggested fix for FND-187117

Assert the cancellation return directly, for example that point_add(R, -R) is
infinity for R = point_mul(G, 1), and add a differential mutation that alters
the lines 39-40 test, since no signature row can reach it.

## Suggested fix for FND-187281

Add an accepted row whose public key, or nonce point R, has x = P - 1, for both parities, and state that x = P + 1 cannot appear because its encoding sets a reserved bit.
