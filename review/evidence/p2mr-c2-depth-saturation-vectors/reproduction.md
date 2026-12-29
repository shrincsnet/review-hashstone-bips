# Reproduction — Add P2MR SHRINCS 0xc2 vectors at depths 32, 33 and 255

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-tapscript-c2.md`

## Cited source locations

- `bip-tapscript-c2.md:206-208` (`Stateful depth D=255-sig[0] and length formula with index width capped at 32 bits`) — FND-327021
- `bip-tapscript-c2/test-vectors.json:1-200` (`200 spend rows: p2mr/ SHRINCS only at D=1, D=2 and stateless; D=32/33/255 only in P2TR rows`) — FND-327021

## Suggested fix for FND-327021

Add rows for the new output type at the saturation depths and at maximum depth, mirroring the existing older-output rows.
