# Reproduction — Add P2MR structural-rejection and OP_EQUAL result vectors for 0xc2 leaves

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-tapscript-c2.md`

## Cited source locations

- `bip-tapscript-c2/test-vectors.json:88-98` (`p2mr/ rows 86-96, control byte 0xc3 at depths 0-2`) — FND-193974
- `bip-tapscript-c2.md:491-518` (`Test vectors: 200 spends, p2mr/ group of 16 leaves of version 0xc2`) — FND-193974
- `bip-0360.mediawiki:229-230` (`Control block length 1 + 32m, m in 0..128; last bit of c[0] must be 1`) — FND-193974
- `src/script/interpreter.cpp:2240-2251` (`VerifyWitnessProgram P2MR: control size, control bit, masked tapleaf hash, root, leaf execution`) — FND-193974
- `src/script/interpreter.h:267-268` (`P2MR_CONTROL_BASE_SIZE and P2MR_CONTROL_MAX_SIZE (1 + 32*128)`) — FND-193974
- `test/functional/feature_p2mr.py:186-201` (`Cleared-bit and bad-size cases built on the secp 0xc0 leaf`) — FND-193974
- `bip-tapscript-c2/test-vectors.json:1-202` — FND-308666
- `bip-tapscript-c2.md:90-145` — FND-308666
- `bip-tapscript-c2.md:242-275` — FND-308666
- `bip-tapscript-c2.md:491-518` — FND-308666
- `src/script/interpreter.cpp:1010-1036` — FND-308666
- `src/script/interpreter.cpp:53-66` — FND-308666
- `src/script/interpreter.cpp:381-397` — FND-308666
- `src/script/interpreter.cpp:502-542` — FND-308666
- `src/script/interpreter.cpp:2018-2067` — FND-308666
- `src/script/interpreter.cpp:2133-2251` — FND-308666

## Suggested fix for FND-193974

Add three P2MR rows with leaf version 0xc2: control byte 0xc2 expecting the control-bit error, a depth-129 control block expecting the control-size error, and a valid depth-128 spend.

## Suggested fix for FND-308666

Add two successful spends. Compare the 6,000-byte element with its 5,999-byte prefix, then compare the result with OP_0. Repeat with two equal elements and OP_1. Recompute the output commitment for each script.
