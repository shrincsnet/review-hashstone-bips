# Recorded evidence — Add missing negative and edge-case test vectors for BIP 360 and P-521 Schnorr

Question: Should we add a BIP 360 spending vector with an initial 0x50-prefixed stack element and a P-521 Schnorr vector that rejects (r, n-s)?

## FND-322649 — BIP 360 spending vectors omit 0x50 at the start of an initial item

- Severity: **informational** · Reviews: 3
- Full record: [FND-322649](https://shrincs.review/findings/FND-322649/)

The only two witness elements starting with 0x50 in p2mr_spending.json are last. No spend checks that an initial stack element beginning with that byte reaches the script unchanged.

### What is happening

This concerns the BIP 360 spending examples, not SHRINCS. In p2mr_spending.json, only two witness elements begin with 0x50. Both come last. No example puts that byte at the start of an initial stack element.

### Why it matters

A reader that also drops an argument beginning with 0x50 could pass these examples. A script that expects the argument would then receive an empty stack.

## FND-333997 — No P-521 Schnorr vector rejects (r, n-s), so a verifier accepting both s forms passes all 23

- Severity: **informational** · Reviews: 2
- Full record: [FND-333997](https://shrincs.review/findings/FND-333997/)

All five valid bip-p521-schnorr rows have s <= n/2 and no invalid row changes a valid s to n-s. A verifier accepting sG=R+eP or (n-s)G=R+eP matches all 23 rows and a 26-case differential sample yet accepts (r,n-s) that step 6 rejects. Current reference and library verifiers reject it.

### What is happening

This concerns the published vectors, not the scheme's code. All five valid rows of test-vectors.csv have s at most n/2, and no invalid row replaces a valid row's s with n - s. A verifier that accepts s·G = R + e·P or (n - s)·G = R + e·P passes all 23 rows and a 26-case differential sample, yet accepts the (r, n - s) form line 105 rejects.

### Why it matters

A protocol that accepts both ECDSA s values under one P-521 key passes every published vector while admitting a second encoding of each signature. The reference verifier and libsecp521r1 reject it today.
