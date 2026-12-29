# Reproduction — Clarify in the 0xc2 BIP that repeated checks of one SHRINCS key consume separate stateful positions

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-tapscript-c2.md`

## Cited source locations

- `bip-tapscript-c2.md:165-168` (`SHRINCS public key is the 48-byte pk_seed, sl_root, sf_root key defined by BIP363`) — FND-321993
- `bip-tapscript-c2.md:198-208` (`stateful SHRINCS check charged 160; indicator 255 is stateless, otherwise stateful at depth 255 minu`) — FND-321993
- `bip-tapscript-c2.md:214-222` (`step 7 computes msg per check, step 8 verifies sig' over it via shrincs_verify with fixed ctx`) — FND-321993
- `bip-tapscript-c2.md:234-240` (`msg is TapSighash over SigMsg and extension; codesep_pos is last executed OP_CODESEPARATOR position `) — FND-321993
- `bip-tapscript-c2.md:472-474` (`only state guidance: reusing a stateful signing position weakens the key; rollback framing, no per-c`) — FND-321993

## Suggested fix for FND-321993

Add one Security sentence: repeated checks of one key are separate signings whenever `codesep_pos` or `hash_type` differs, each consuming its own stateful position, or use the stateless form for extra checks.
