# Reproduction — Stop p2mr.py from passing vectors when asserts are stripped

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360/ref-impl/python/p2mr.py`

## Cited source locations

- `bip-0360/ref-impl/python/p2mr.py:1-6` (`docstring Usage: python -m p2mr`) — FND-195909
- `bip-0360/ref-impl/python/p2mr.py:354-370` (`error-case asserts in run_single_test`) — FND-195909
- `bip-0360/ref-impl/python/p2mr.py:377-398` (`leaf hash, Merkle root and scriptPubKey asserts`) — FND-195909
- `bip-0360/ref-impl/python/p2mr.py:405-420` (`address and control-block asserts`) — FND-195909
- `bip-0360/ref-impl/python/p2mr.py:427-432` (`return True and except AssertionError return False`) — FND-195909
- `bip-0360/ref-impl/python/p2mr.py:434-465` (`negative_structure_tests explicit raises including under python -O`) — FND-195909
- `bip-0360/ref-impl/python/p2mr.py:468-483` (`BIP360_tests vector loop, count print and SystemExit`) — FND-195909

## Suggested fix for FND-195909

Refuse to run when `__debug__` is false, or replace the vector asserts with explicit `raise` statements.
