# Recorded evidence — Add long-message and sk = 1 P-521 Schnorr test vectors

Question: Should the P-521 Schnorr vector set include a message over 255 bytes and a secret key of 1?

## FND-195165 — No P-521 Schnorr vector has a message over 255 bytes, so the second length byte is untested

- Severity: **informational** · Reviews: 3
- Full record: [FND-195165](https://shrincs.review/findings/FND-195165/)

The 23 CSV vectors include an empty message but none over 100 bytes, and the differential script uses at most 77 bytes, so every framed part is under 256 bytes and a length encoding that keeps only the low byte passes all of them while diverging at 6,000 bytes.

### What is happening

The empty case is covered, by the third vector. No vector, and no case
in the differential script, has a message over 255 bytes, so the length
bytes above the last one are always zero in every test. Writing only
the low byte of each length passes everything and still disagrees with
the text at 6,000 bytes.

### Why it matters

An implementation with that slip would accept and produce signatures
that conforming implementations reject for longer messages, and no
pinned test would show it. The text invites uses beyond a 32-byte
sighash, where such messages can occur.

## FND-191216 — gen_vectors.py omits sk = 1, leaving the generator-key edge untested

- Severity: **informational** · Reviews: 3
- Full record: [FND-191216](https://shrincs.review/findings/FND-191216/)

The five valid cases in gen_vectors.py use sk = 3, three deterministic random keys and sk = n-1; no case uses sk = 1 (pubkey = G), so the generator-key edge has no published vector.

### What is happening

No valid case uses secret key 1. With d = 1 the public key
is the generator point G itself, the smallest legal secret
and a natural boundary for the 1 <= d < n check. Because the
generator never emits such a case, the published vectors do
not pin the encoding of G as a pubkey or a signature made
with d = 1.

### Why it matters

This is a coverage gap, not a demonstrated defect. The
reference implementation accepts d = 1, and the boundary is
exercised at the other end by n-1. The risk is small but
real: an implementation that mishandles the d = 1 boundary
would pass every published vector.
