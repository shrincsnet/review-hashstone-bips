# Reproduction — Fix input parsing in the P-521 libsecp521r1_verify.c harness

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-p521-schnorr/differential.py`
- `bip-p521-schnorr/libsecp521r1_verify.c`

## Cited source locations

- `bip-p521-schnorr/libsecp521r1_verify.c:9-12` (`unhex`) — FND-186344
- `bip-p521-schnorr/libsecp521r1_verify.c:14-26` (`main char m[1000], unsigned char msg[500], and scanf("%999s %999s %999s", a, m, s)`) — FND-195102
- `bip-p521-schnorr.md:15-18` (`Abstract: Arbitrary-length messages`) — FND-195102
- `bip-p521-schnorr.md:71-107` (`Default signing (L75) and Verification (L97): message m of any length`) — FND-195102
- `bip-p521-schnorr/differential.py:60-84` (`main random message lengths [0,1,32,32,77] and assert len(out) == len(cases) (L74)`) — FND-195102
- `bip-p521-schnorr/reference.py:108-156` (`sign and verify accepting arbitrary-length byte strings msg`) — FND-195102

## Suggested fix for FND-186344

Return the underlying error directly instead of discarding it or continuing with invalid state, and add a unit test covering this failure path.

## Suggested fix for FND-195102

Read complete newline-delimited records in bip-p521-schnorr/libsecp521r1_verify.c with getline (or dynamic buffers) and reject malformed lines explicitly instead of scanning fixed 999-character whitespace tokens, and add a message of at least 500 bytes to the message lengths sampled in bip-p521-schnorr/differential.py line 68.
