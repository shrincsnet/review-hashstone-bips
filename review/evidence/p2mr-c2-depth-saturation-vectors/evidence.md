# Recorded evidence — Add P2MR SHRINCS 0xc2 vectors at depths 32, 33 and 255

Question: Should the p2mr/ rows in bip-tapscript-c2/test-vectors.json pin SHRINCS signature handling at depths 32, 33 and 255, as the existing P2TR c2/ rows already do?

## FND-327021 — P2MR 0xc2 vectors never spend a SHRINCS signature at depth 32, 33 or 255

- Severity: **informational** · Reviews: 2
- Full record: [FND-327021](https://shrincs.review/findings/FND-327021/)

All 16 p2mr/ rows use SHRINCS depths 1-2 or stateless; the D=32/33 index-width saturation and D=255 maximum are pinned only in P2TR c2/ rows, so a P2MR-only length error at those depths passes this file.

### What is happening

In the shared vectors, the new output type only ever spends shallow signatures, depth one or two, plus the stateless form. The width-saturation depths and the maximum depth appear only under the older output type. Coverage stops exactly at the seam between the two output types.

### Why it matters

An implementation that gets the signature length wrong only for the new output type at those depths passes every relevant row. The formula is pinned, but not where the new output type would exercise it.
