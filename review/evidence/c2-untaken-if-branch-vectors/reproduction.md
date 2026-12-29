# Reproduction — Add 0xc2 vectors for a 48-byte SHRINCS check in an unexecuted OP_IF branch

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-tapscript-c2.md`

## Cited source locations

- `bip-tapscript-c2.md:105-121` — FND-325051
- `bip-tapscript-c2.md:125-132` — FND-325051
- `bip-tapscript-c2.md:188-203` — FND-325051
- `bip-tapscript-c2.md:251-255` — FND-325051
- `bip-tapscript-c2.md:381-382` — FND-325051
- `bip-tapscript-c2/test-vectors.json:78-78` — FND-325051
- `bip-tapscript-c2/test-vectors.json:152-153` — FND-325051
- `src/script/interpreter.cpp:368-423` — FND-325051
- `src/script/interpreter.cpp:560-611` — FND-325051
- `src/script/interpreter.cpp:1171-1215` — FND-325051
- `src/script/interpreter.cpp:1905-1927` — FND-325051
- `src/script/interpreter.cpp:2032-2054` — FND-325051
- `src/script/interpreter.cpp:2131-2147` — FND-325051
- `src/script/interpreter.cpp:2385-2399` — FND-325051
- `src/script/script.h:66-91` — FND-325051
- `src/crypto/shrincs.cpp:343-387` — FND-325051
- `src/test/data/pq_script_assets.json:1604-1616` — FND-325051
- `src/test/pq_script_assets_tests.cpp:75-122` — FND-325051
- `test/functional/feature_tapscript_c2.py:265-320` — FND-325051
- `test/functional/feature_tapscript_c2.py:400-423` — FND-325051
- `src/test/large_stack_item_tests.cpp:35-48` — FND-325051
- `src/test/large_stack_item_tests.cpp:162-206` — FND-325051

## Suggested fix for FND-325051

Add fixed-expectation vectors with an untaken OP_IF branch holding a 48-byte key and a stateless signature, and with an invalid 5777-byte signature there. Pair the first with executed checks that leave the budget below 750.
