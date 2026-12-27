# Recorded evidence — Clarify P-521 Schnorr batch verification: independent weights, empty batch, error bound

Question: Should the P-521 Schnorr batch verification section require independent weights, reject empty batches, and state a numeric false-accept bound?

## FND-196274 — bip-p521-schnorr L115 omits independence of batch weights; equal weights let invalid signatures cancel

- Severity: **informational** · Reviews: 3
- Full record: [FND-196274](https://shrincs.review/findings/FND-196274/)

bip-p521-schnorr.md L115 draws a_2..a_u uniformly from [1,n-1] but does not require mutual independence. If one uniform a is reused for every weight, two signatures with s_1+d and s_2-d leave sum(a_i*s_i) unchanged for every a: the batch equation holds while each signature fails step 6.

### What is happening

The sentence does not say the weights are independent, jointly or otherwise. A verifier that draws one uniform value a and uses it for every weight satisfies "each weight is uniform" and "drawn after all inputs", yet the batch equation then only tests the unweighted sum. Changing one signature's scalar from s_1 to s_1 + d and another's from s_2 to s_2 - d leaves the sum of the scalars unchanged for every a, so the batch passes although both signatures are individually invalid.

### Why it matters

The cancellation is deterministic: it does not depend on the value of a, so unpredictability of a is not enough. The draft's guarantee at line 118 therefore cannot follow from the stated draw. No batch verifier exists in the pinned node, and there are no batch test vectors, so the wording is the only place the requirement can be stated.

## FND-198619 — Batch verification text omits the empty-batch rejection the adopted profile requires

- Severity: **informational** · Reviews: 3
- Full record: [FND-198619](https://shrincs.review/findings/FND-198619/)

bip-p521-schnorr.md L110-118 gives Batch verification for u triples with no lower bound on u: at u = 0 no a_1 exists and empty sums make step 3 hold; the libp521/v4 profile the bip adopts unchanged (packed.md L224-227) rejects an empty batch and verifies a singleton directly.

### What is happening

This finding is about the BIP text, not about SHRINCS. The Batch verification section places no lower bound on u. At u = 0 the instruction to choose a_1 = 1 has no first triple to refer to, and if the sums are read as empty then step 3's equality is 0 = 0 and holds. Neither reading rejects the empty batch, while the libp521/v4 profile the document adopts unchanged requires rejecting it.

### Why it matters

No implementation in the cited trees performs batch verification yet, so no current acceptance decision changes. The text is still ambiguous at u = 0 and misses a requirement of the profile it cites; a reader implementing only these lines has no rule for an empty batch, while every batch of one or more triples follows the profile. Informational: a clarity defect in the specification.

## FND-191085 — P-521 batch verification leaves its false-accept bound unquantified

- Severity: **informational** · Reviews: 3
- Full record: [FND-191085](https://shrincs.review/findings/FND-191085/)

The P-521 Schnorr draft says batch and individual verification agree except with negligible probability, but gives no numeric bound and cites proofs only for framing and scalar reduction; reference.py has no batch verifier. The bound is at most 1/(n-1), about 2^-521, for independent weights.

### What is happening

This is about the draft text, not SHRINCS itself. "Negligible" is not a figure traceable to the cited proofs or reference code. The public key and nonce points are finite and the weights are nonzero scalars, so the batch false-accept probability has a short exact upper bound; the draft omits it and does not distinguish independent weights from seeded CSPRNG weights.

### Why it matters

An implementer cannot tell whether the probability is 2^-128, 2^-256 or 2^-521, or that seeded weights rely on a computational assumption. This is a documentation gap, not a runtime defect: the node has no batch verifier.
