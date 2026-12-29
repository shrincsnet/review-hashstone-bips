# Reproduction — Document P2TR-to-P2MR linkability in BIP 360 migration text

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360.mediawiki`

## Cited source locations

- `bip-0360.mediawiki:127-137` (`Design: commit directly to the Merkle root, no internal key, no tweak; TapLeaf/TapBranch constructio`) — FND-318134
- `bip-0360.mediawiki:177-185` (`P2MR Trade-Offs: privacy trade-off paragraph; line 183 same-privacy statement`) — FND-318134
- `bip-0360.mediawiki:207-217` (`ScriptPubKey: OP_2 OP_PUSHBYTES_32 <hash>; <hash> is the 32-byte Merkle root`) — FND-318134
- `bip-0360.mediawiki:304-306` (`Security: similarity enables users to easily migrate script trees from P2TR outputs to P2MR outputs`) — FND-318134
- `bip-0360.mediawiki:191-193` (`Specification: disable the key path by omitting the internal key and the tap tweak step`) — FND-318134

## Suggested fix for FND-318134

Add to the trade-off or migration paragraph that a P2MR output is the root itself, that a
P2TR output over a published internal key can be matched by recomputation, and that migration
should use fresh leaf material.
