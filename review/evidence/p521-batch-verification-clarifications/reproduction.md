# Reproduction — Clarify P-521 Schnorr batch verification: independent weights, empty batch, error bound

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-p521-schnorr.md`

## Cited source locations

- `bip-p521-schnorr.md:110-118` (`Batch verification step 2 weight draw and L118 equivalence claim`) — FND-196274
- `bip-p521-schnorr.md:110-118` (`Batch verification`) — FND-198619
- `bip-p521-schnorr/test-vectors.csv:1-24` (`test-vectors.csv header and 23 rows`) — FND-198619
- `bip-p521-schnorr.md:110-122` (`Batch verification and proof citation`) — FND-191085
- `bip-p521-schnorr.md:64-69` (`Quantified key-draw rejection probability`) — FND-191085
- `bip-p521-schnorr.md:137-139` (`Quantified modulo-bias probability`) — FND-191085
- `bip-p521-schnorr/reference.py:135-163` (`Single-signature verify and self-tests; no batch verifier`) — FND-191085

## Suggested fix for FND-196274

Require the weights to be drawn independently, for example "independently and uniformly" from [1, n-1], and state that a derivation from a shared seed must produce mutually independent values.

## Suggested fix for FND-198619

Add "Reject an empty batch. Verify a singleton directly." to the Batch verification steps, as the cited profile does.

## Suggested fix for FND-191085

After the batch paragraph, state that for independent uniform weights any batch with an invalid signature is accepted with probability at most 1/(n-1), about 2^-521 (zero if only the fixed first term is nonzero), and that CSPRNG-derived weights give the corresponding computational bound.
