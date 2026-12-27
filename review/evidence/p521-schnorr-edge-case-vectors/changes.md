# Changes and sources — Add P-521 Schnorr vectors and tests for point cancellation and x = P-1

No current row reaches point_add's equal-x, opposite-y return, and none uses a public key or nonce point with x = P-1. Add a direct cancellation assertion, a differential mutation for that branch, and accepted P-1 rows for both parities. Also document that x = P+1 cannot be encoded because it sets a reserved bit.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-p521-schnorr/reference.py` | Directly asserts that point_add(R, -R) is infinity, since no signature row reaches that branch. | [FND-187117](https://shrincs.review/findings/FND-187117/) |
| `bip-p521-schnorr/reference.py` | Documents and checks that x = P and x = P + 1 are rejected by decode_point, the latter because its encoding sets a reserved bit. | [FND-187281](https://shrincs.review/findings/FND-187281/) |