# Recorded evidence — Add wrong-length signature vectors to the P-521 Schnorr test vectors

Question: Should the P-521 Schnorr test vectors include signatures of 131 and 133 bytes that are otherwise valid, so verifiers without a length check are caught?

## FND-315806 — A P-521 Schnorr verifier with no signature length check can still pass all 23 specification vectors

- Severity: **informational** · Reviews: 3
- Full record: [FND-315806](https://shrincs.review/findings/FND-315806/)

Row 16 drops the last byte of a valid signature and row 20 appends one, so s changes and both fail anyway. A verifier with no length check that reads s as all bytes after the first 66 passes all 23 rows, yet accepts r, 00, s (133 bytes) and r, s without its leading 00 (131).

### What is happening

This concerns the P-521 Schnorr specification's vectors, not the SHRINCS scheme. Its two wrong-length rows can be rejected without any length check. Row 16 drops the last byte of a valid signature and row 20 appends a zero byte, so both change the value of *s*. A verifier with no length check that reads *s* as every byte after the first 66, as reference.py does on line 144, still rejects both: the first fails the curve equation, the second fails *s* < *n*. It passes all 23 rows. Yet it accepts a valid signature with a zero byte inserted before *s* (133 bytes), or with the leading zero byte of *s* removed (131 bytes).

### Why it matters

The specification and reference.py both reject wrong lengths, no implementation is known to lack the check, and in transactions bip-tapscript-c2 fixes the length first. An implementation used elsewhere could omit the check, pass every vector, and accept more than one byte string for the same signature, which the strong unforgeability listed on line 37 rules out.
