# Recorded evidence — Add witness v2 non-zero padding invalid vector to BIP 350

Question: Should BIP 350 include an invalid test vector for a 32-byte witness version 2 program with non-zero padding bits, so decoders that skip the padding check only for version 2 are caught?

## FND-393823 — BIP 350 vectors omit a non-zero padding row for 32-byte witness v2 addresses

- Severity: **informational** · Reviews: 2
- Full record: [FND-393823](https://shrincs.review/findings/FND-393823/)

BIP 350 requires rejecting non-zero padding for every witness version, but its only non-zero-padding invalid row (line 210) is witness version 1. A decoder that skips that check only for version 2 passes all 44 listed vectors and maps 16 distinct 62-character bc1z strings to one 32-byte program.

### What is happening

This is about the BIP 350 test vectors, not SHRINCS itself. The only invalid row for non-zero padding (line 210) is a witness version 1 address. No row applies non-zero padding to witness version 2. A decoder that omits the padding-zero check only when the version is 2 passes all 44 listed vectors, yet accepts 15 malformed 62-character bc1z strings that decode to the same 32-byte witness program as the valid BIP 360 example.

### Why it matters

A wallet or test harness that relies on the listed vectors can accept a non-canonical version 2 address while every vector passes, so one 32-byte program has 16 accepted encodings instead of one. The text and the reference decoders still reject non-zero padding, so no implementation is shown wrong; the gap leaves a specified rejection untested for version 2.
