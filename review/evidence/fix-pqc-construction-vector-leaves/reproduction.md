# Reproduction — Replace OP_SUCCESS127 leaf endings in P2MR pqc construction vectors

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360.mediawiki`
- `bip-0360/ref-impl/common/tests/data/p2mr_pqc_construction.json`

## Cited source locations

- `bip-0360/ref-impl/common/tests/data/p2mr_pqc_construction.json:17-231` (`Keyed leaves: leafVersion 192 scripts ending 0x7f (asm OP_SUBSTR) with priv_key; lightning-contract `) — FND-309230
- `bip-0360.mediawiki:225-239` (`Script path validation: control block, tapleaf hash, execute the script under BIP 342`) — FND-309230
- `bip-0360.mediawiki:326-332` (`Test Vectors and Reference Code: names p2mr_construction.json only`) — FND-309230
- `bip-0360/ref-impl/python/p2mr.py:468-483` (`BIP360_tests: runs p2mr_construction.json and p2mr_pqc_construction.json`) — FND-309230
- `bip-0360/ref-impl/common/tests/data/p2mr_construction.json:95-113` (`p2mr_simple_lightning_contract with OP_CHECKSIG leaves (same descriptions)`) — FND-309230
- `src/script/script.cpp:413-419` (`IsOpSuccess: 80, 98, 126-129, 131-134, 137-138, 141-142, 149-153, 187-254`) — FND-309230
- `src/policy/policy.h:118-131` (`STANDARD_SCRIPT_VERIFY_FLAGS includes SCRIPT_VERIFY_DISCOURAGE_OP_SUCCESS (policy only)`) — FND-309230

## Suggested fix for FND-309230

Replace the final 0x7f with a real check, for example OP_CHECKSIG in a version 0xc2 leaf with a SHRINCS or P-521 key, or state in the file and in the BIP that 0x7f is a placeholder that makes the leaf spendable by anyone.
