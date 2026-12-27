# Recorded evidence — Tidy P-521 Schnorr spec: zero e and s notes, stray length check, post-quantum warning

Question: Should the P-521 Schnorr draft document that e = 0 and s = 0 are not special, drop the stray len(a) check from key generation, and add the non-post-quantum warning its companion BIPs carry?

## FND-189703 — The draft rejects a zero nonce and says why no vector has one, but never mentions a zero challenge

- Severity: **informational** · Reviews: 4
- Full record: [FND-189703](https://shrincs.review/findings/FND-189703/)

bip-p521-schnorr.md fails on k = 0 (L81) and notes no vector can hold one (L158), but never mentions e = 0, accepted iff s*G = R (L104-105). No vector can reach it (129 of 2^528 hashes): a verifier rejecting e = 0 still passes every vector. Generic forging via e = 0 costs ~2^521 hashes.

### What is happening

This concerns a P-521 Schnorr draft, not SHRINCS. The draft never mentions e = 0. Line 105 then accepts exactly when s*G = R, and P drops out of that equation; the reference code and the vendored libsecp521r1 copy agree. e = 0 needs a hash output divisible by n (129 of 2^528), so no vector with it can be built, and unlike for k the draft does not say so.

### Why it matters

Not for unforgeability: with s chosen first, R = s*G and r are fixed, and acceptance needs the SHAKE256 output to hit those 129 values, about 2^521 hash calls; a collision search does not help, the target being fixed. But a verifier that rejects e = 0, as line 81 does for k, or mishandles it in a rewritten multiplication passes every vector, and the draft's random test almost surely.

## FND-191758 — bip-p521-schnorr lists s = 0 as invalid without noting a valid zero scalar cannot be constructed

- Severity: **informational** · Reviews: 4
- Full record: [FND-191758](https://shrincs.review/findings/FND-191758/)

bip-p521-schnorr.md L173 lists s = 0 as invalid while L158 explains only k = 0 cannot be constructed. L103 rejects only s >= n and L105 accepts s = 0 when R = -eP; valid s = 0 is a random-oracle fixed point (~2^521 trials). The public C header omits the scalar range; an internal comment states it.

### What is happening

This is about the P-521 Schnorr draft, not SHRINCS. The `s = 0` bullet is ambiguous: the vector is false only because it reuses a real nonce point while the equation with zero scalar would require `R = -eP`. A genuinely valid zero-scalar signature is a random-oracle fixed point costing about as much as finding the discrete logarithm, like a zero nonce, so no vector can contain one; the draft gives that explanation only for the nonce.

### Why it matters

An implementer skimming the invalid-case list could add a parser rule rejecting zero scalar. That would agree with every published vector and with the draft main rule, and diverge only on an input nobody can construct. The public C header likewise names only the 132-byte layout and does not state the scalar range `0 <= s < n`, although an internal source comment does.

## FND-192498 — Public key generation step 1 checks undeclared input a via len(a) != 32

- Severity: **informational** · Reviews: 3
- Full record: [FND-192498](https://shrincs.review/findings/FND-192498/)

bip-p521-schnorr.md line 64 checks len(a) != 32 in Public key generation even though its only input is sk. It is a copy-paste leftover from Default signing line 78; Verification and Batch verification reference no undeclared inputs.

### What is happening

The len(a) not equal to 32 check in Public key generation references an input a that the algorithm never receives. It is a copy-paste leftover from Default signing. Neither Verification at lines 93 to 106 nor Batch verification at lines 110 to 116 references any undeclared input.

### Why it matters

The impact is editorial only. Implementers already know public key generation depends solely on the secret key, so no interoperability defect arises, though the step cannot be implemented literally as written.

## FND-196340 — P-521 Schnorr BIP omits the non-post-quantum and NIST IR 8547 warning its companion carries

- Severity: **informational** · Reviews: 3
- Full record: [FND-196340](https://shrincs.review/findings/FND-196340/)

bip-p521-schnorr.md gives P-521's 2^260 discrete-log security rationale but never mentions Shor's algorithm, post-quantum status or NIST IR 8547, while bip-tapscript-c2.md lines 39-41 and bip-0360.mediawiki line 41 state those limits.

### What is happening

This is a documentation omission in one BIP, not a defect in the signature scheme. bip-p521-schnorr.md has no sentence on Shor's algorithm, post-quantum security or NIST IR 8547; its 2^260 security rationale appears without that warning, so a reader of this document alone is not told its 66-byte keys fail the post-quantum property stated in its companion.

### Why it matters

A reader, implementer or wallet author who consults only bip-p521-schnorr.md can mistake a 521-bit curve for post-quantum protection or treat a key using only P-521 as falling within the NIST IR 8547 hybrid exception. No signature or validation rule changes; the gap is in reader guidance.
