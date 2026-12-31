# Reproduction — Allow OP_SIZE length reads in Wayscript invariant 1

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360/ref-impl/python/p2mr.py`

## Cited source locations

- `bip-wayscript.md:201-223` (`Large elements, reads and copies`) — FND-357671
- `bip-wayscript.md:517-546` (`OP_SIZE and invariant 1`) — FND-357671
- `bip-wayscript.md:159-168` (`Initial budget and witness count`) — FND-357671
- `bip-waystone.md:65-82` (`Control block and initial stack`) — FND-357671
- `bip-0360/ref-impl/python/p2mr.py:65-77` (`CompactSize encoding branches`) — FND-357671
- `src/script/interpreter.cpp:987-995` (`OP_SIZE`) — FND-357671
- `src/script/interpreter.cpp:996-1004` (`OP_SIZE`) — FND-357671
- `src/test/script_tests.cpp:1743-1797` (`script_witness_representation`) — FND-357671
- `src/test/data/pq_script_assets.json:1018-1036` (`c2/size`) — FND-357671
- `src/test/large_stack_item_tests.cpp:97-160` (`Compare and truth_values`) — FND-357671
- `bip-wayscript.md:297-313` (`Reference Implementation and Test Vectors`) — FND-357671
- `bip-wayscript.md:425-427` (`Budget without the BIP342 offset`) — FND-357671

## Suggested fix for FND-357671

Allow OP_SIZE to read the length in invariant 1. Keep the restriction on reading the contents. Measuring the length need not inspect the bytes.
