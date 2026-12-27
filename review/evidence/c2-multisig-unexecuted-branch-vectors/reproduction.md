# Reproduction — Add 0xc2 vectors for OP_CHECKMULTISIG in unexecuted branches

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-tapscript-c2.md`

## Cited source locations

- `bip-tapscript-c2.md:125-132` (`Script execution: BIP342 rules with two modifications; every other opcode keeps its BIP342 definitio`) — FND-193649
- `bip-tapscript-c2.md:509-514` (`c2/ vector group: covers a push in an unexecuted branch and the inherited BIP342 rules`) — FND-193649
- `bip-tapscript-c2/test-vectors.json:77` (`entry 75 c2/multisig, script 000000ae, executed, the only multisig leaf`) — FND-193649
- `src/test/data/pq_script_assets.json:1584-1591` (`entry 75 c2/multisig, script 000000ae, executed, the only multisig leaf`) — FND-193649
- `src/script/interpreter.cpp:584-610` (`disabled opcodes rejected even when unexecuted (0xae/0xaf not listed); opcode switch entered only wh`) — FND-193649
- `src/script/interpreter.cpp:1217-1220` (`OP_CHECKMULTISIG(VERIFY): SCRIPT_ERR_TAPSCRIPT_CHECKMULTISIG for any tapscript sigversion`) — FND-193649
- `test/functional/feature_tapscript_c2.py:308` (`multisig leaf OP_0 OP_0 OP_0 OP_CHECKMULTISIG, executed (expected failure at line 466)`) — FND-193649
- `test/functional/feature_taproot.py:1053-1055` (`leaf 0xc0 disabled_checkmultisig(verify) spenders, executed only`) — FND-193649
- `src/test/large_stack_item_tests.cpp:162-206` (`random_scripts: random opcodes incl. OP_CHECKMULTISIG and OP_IF, compared between two entry points o`) — FND-193649

## Suggested fix for FND-193649

Add 0xc2 vectors and functional cases with the leaf OP_0 OP_IF OP_CHECKMULTISIG OP_ENDIF OP_1 (00 63 ae 68 51), expected to succeed, and its OP_CHECKMULTISIGVERIFY twin. Pair each with OP_1 for OP_0 (51 63 ae 68 51), failing with the tapscript multisig error. No signature is needed.
