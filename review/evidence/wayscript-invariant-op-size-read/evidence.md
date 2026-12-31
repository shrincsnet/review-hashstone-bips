# Recorded evidence — Allow OP_SIZE length reads in Wayscript invariant 1

Question: Should Wayscript invariant 1 explicitly permit OP_SIZE to read an element's length, given that the replacement-based definition of a read already allows it?

## FND-357671 — Wayscript invariant 1 omits the read by OP_SIZE

- Severity: **informational** · Reviews: 3
- Full record: [FND-357671](https://shrincs.review/findings/FND-357671/)

Wayscript defines a read by what changes when an element is replaced. OP_SIZE pushes a different number for 521 and 600 bytes. The rule permits this read, but invariant 1 lists only a consuming signature opcode and the final check.

### What is happening

This concerns the Wayscript rationale. Lines 528-530 say only a signature opcode consuming a large element or the final check reads it. OP_SIZE also reads it by the stated definition. Replacing 521 bytes with 600 changes the number pushed from 521 to 600 while leaving the element in place.

### Why it matters

A test that enforces invariant 1 as written would flag the length check that lines 517-519 recommend for distinguishing signatures. The execution rule itself is clear.
