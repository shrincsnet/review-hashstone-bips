# Recorded evidence — Add P-521 Schnorr vectors and tests for point cancellation and x = P-1

Question: Should the P-521 Schnorr test suite cover the point_add cancellation branch and the accepted x = P-1 boundary?

## FND-187117 — No P-521 Schnorr test vector reaches point_add's equal-x opposite-y return

- Severity: **informational** · Reviews: 3
- Full record: [FND-187117](https://shrincs.review/findings/FND-187117/)

None of the 23 rows of bip-p521-schnorr/test-vectors.csv reaches point_add's return-None branch for equal x and opposite y: every equal-x call is a doubling. Disabling that return leaves all 23 results unchanged, and differential.py mutates inputs, not the code.

### What is happening

This is a finding about the P-521 Schnorr draft's reference files, not about
SHRINCS. No row reaches lines 39-40: in a line-by-line transcription of the
arithmetic, every equal-x call across the 23 rows (10,879 calls) is a doubling
with y1 == y2 and takes line 41. A copy of point_add without lines 39-40 still
gives all 23 results. The differential script mutates only signature, key and
message bytes, never this check. The branch would need r = -(e*pk), a fixed
point of the challenge hash, so no short row reaches it.

### Why it matters

It is a test-vector coverage gap, not a runtime defect: the reference returns
infinity correctly, but a change that disables lines 39-40 is reported by no
vector and no differential case, because every input takes the doubling branch
only.

## FND-187281 — Test vectors omit the accepted boundary x = P - 1; x = P + 1 is unencodable

- Severity: **informational** · Reviews: 3
- Full record: [FND-187281](https://shrincs.review/findings/FND-187281/)

23 rows of bip-p521-schnorr/test-vectors.csv contain no public key or R with x = P - 1 (on the curve, accepted by decode_point L81-91); only reject-side x = P rows 7, 13, 21. x = P + 1 = 2^521 sets the 0x02 reserved bit and is rejected at L77 before the range check.

### What is happening

This finding concerns the bip-p521-schnorr specification, not SHRINCS itself. No row uses x = P - 1 = 2^521 - 2. That value is a field element, is on the curve, and the reference decoder (bip-p521-schnorr/reference.py, lines 75-91) accepts it. Only the reject side, x = P, appears, in rows 7, 13 and 21. The other named boundary, x = P + 1 = 2^521, has no packed66 encoding: its first byte is 0x02, which the reserved-bit mask 0x7e rejects at line 77 before any range check.

### Why it matters

Informational only; no defect is claimed. Across all 23 rows no accepted x coordinate lies within 2^518 of P. A decoder whose range check was changed to x >= P - 1, wrongly rejecting x = P - 1, would reproduce every expected result in the file. The x = P rows assert only FALSE, so they do not separate rejection at parsing from a later signature mismatch.
