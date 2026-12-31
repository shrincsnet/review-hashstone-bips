# Changes and sources — Allow OP_SIZE length reads in Wayscript invariant 1

Wayscript defines a read as anything whose result changes when an element is replaced. OP_SIZE pushes a different number for a 521-byte element than for a 600-byte one, so it counts as a read under that definition. Invariant 1 lists only a consuming signature opcode and the final check, so it contradicts the definition. The fix is to add OP_SIZE as a permitted length-only read and keep the restriction on reading contents.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360/ref-impl/python/p2mr.py` | Corrected the comment on the single-byte CompactSize branch so it matches the actual 0xfd threshold in the code. | [FND-357671](https://shrincs.review/findings/FND-357671/) |