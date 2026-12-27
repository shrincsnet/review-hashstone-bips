# Reproduction — Add 0xc2 vectors pinning budget charging rules, boundary signatures, and script size limits

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-tapscript-c2.md`

## Cited source locations

- `bip-tapscript-c2.md:190-201` (`signature check steps 1-3: 750 for sig[0] = 255, 160 otherwise on a 48-byte key`) — FND-196388
- `bip-tapscript-c2.md:203-213` (`signature length S from sig[0], and the split rejecting any other length`) — FND-196388
- `src/script/interpreter.cpp:378-396` (`EvalChecksigTapscript: 160/750 charge on a TAPSCRIPT_C2 48-byte key, weight test`) — FND-196388
- `src/script/interpreter.cpp:1906-1914` (`CheckShrincsSignature size test returning SCRIPT_ERR_SHRINCS_SIG_SIZE`) — FND-196388
- `src/script/script.h:82-83` (`VALIDATION_WEIGHT_SHRINCS_STATEFUL 160 and VALIDATION_WEIGHT_SHRINCS_STATELESS 750`) — FND-196388
- `bip-tapscript-c2/test-vectors.json:38` (`row 36: 100-byte 0xff signature, witness [100, 50, 193], weight error`) — FND-196388
- `src/test/data/pq_script_assets.json:759-771` (`row 36: comment, 100-byte 0xff signature and weight error`) — FND-196388
- `test/functional/feature_tapscript_c2.py:248-261` (`drain leaf: one-byte b"\x01" checked against the 33-byte unknown key at 50`) — FND-196388
- `test/functional/feature_tapscript_c2.py:400-402` (`100-byte 0x01 and 0xff indicator tests at the single-leaf budget`) — FND-196388
- `test/functional/feature_tapscript_c2.py:404-423` (`exact-budget padding with full-size SHRINCS signatures`) — FND-196388
- `src/script/interpreter.cpp:424-431` (`EvalChecksigP2MR debits the flat 50; no 160/750 choice`) — FND-196388
- `bip-tapscript-c2.md:247-255` (`Resource limits table: script size and non-push opcode count not limited for leaf 0xc2`) — FND-196745
- `bip-tapscript-c2/test-vectors.json:41-42` (`row 39 c2/mix_stateless valid 237 non-push opcodes and row 40 failure budget pair`) — FND-196745
- `bip-tapscript-c2/test-vectors.json:70-70` (`row 68 c2/push_max 6010-byte leaf script, largest in file`) — FND-196745
- `src/script/interpreter.cpp:551-557` (`MAX_SCRIPT_SIZE check restricted to BASE and WITNESS_V0`) — FND-196745
- `src/script/interpreter.cpp:577-583` (`MAX_OPS_PER_SCRIPT count restricted to BASE and WITNESS_V0`) — FND-196745
- `bip-tapscript-c2/test-vectors.json:1-202` (`200 test spends`) — FND-196958
- `bip-tapscript-c2.md:150-201` (`Public key types and signature check charges`) — FND-196958
- `bip-tapscript-c2.md:249-252` (`Sigops budget start and charge summary`) — FND-196958

## Suggested fix for FND-196388

Add rows in `pq_script_assets.json`, `bip-tapscript-c2/test-vectors.json` and `feature_tapscript_c2.py` for a one-byte signature with a 48-byte key: `{0xff}` at budget 750 (size error) and 749 (weight error), `{0x01}` at 160 and 159, padded as in the mix rows.

## Suggested fix for FND-196745

Add a valid c2 spend with a leaf script over 10,000 bytes, such as repeated OP_1 OP_DROP ending in OP_1, within standard weight and stack limits; keep a distinct >201-opcode row so both limits stay pinned.

## Suggested fix for FND-196958

Add, for each rule, one spend whose budget ends at exactly 0 and one at -1; for empty signatures one valid spend ending at 0 is enough.
