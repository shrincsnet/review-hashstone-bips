# Reproduction — Warn that 0xc2 leaves in P2TR outputs remain exposed to quantum key-path spends

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-tapscript-c2.md`

## Cited source locations

- `bip-tapscript-c2.md:95-96` (`Specification applicability to BIP 341 P2TR and BIP 360 P2MR`) — FND-188651
- `bip-tapscript-c2.md:470-484` (`Security section omitting P2TR key-path CRQC warning`) — FND-188651

## Suggested fix for FND-188651

Add a Security warning in `bip-tapscript-c2.md` stating that 0xc2 SHRINCS leaves in Pay-to-Taproot outputs remain exposed to quantum key-path recovery (even with a nothing-up-my-sleeve internal key), and that post-quantum wallets must use BIP 360 Pay-to-Merkle-Root outputs instead.
