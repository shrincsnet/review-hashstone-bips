# Changes and sources — Add P2MR SHRINCS 0xc2 vectors at depths 32, 33 and 255

The 16 p2mr/ rows only cover SHRINCS depths 1-2 and stateless signatures. The index-width saturation at D=32/33 and the maximum depth D=255 are tested only for P2TR, so a length error specific to P2MR at those depths would go unnoticed. Mirroring the existing P2TR rows for the new output type closes the gap.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-tapscript-c2.md` | States that the p2mr/ vectors do not exercise SHRINCS depths 32, 33 and 255, which are only covered by the P2TR c2/ rows. | [FND-327021](https://shrincs.review/findings/FND-327021/) |