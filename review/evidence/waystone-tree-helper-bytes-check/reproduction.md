# Reproduction — Add leaf-script bytes check to Waystone taproot_tree_helper

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360/ref-impl/python/p2mr.py`

## Cited source locations

- `bip-waystone.md:115-126` — FND-397300
- `bip-0341.mediawiki:203-218` — FND-397300
- `bip-0360/ref-impl/python/p2mr.py:59-88` — FND-397300
- `test/functional/test_framework/script.py:864-881` — FND-397300
- `test/functional/test_framework/script.py:429-464` — FND-397300
- `src/script/interpreter.cpp:2070-2073` — FND-397300
- `bip-0141.mediawiki:41-57` — FND-397300

## Suggested fix for FND-397300

Add the same isinstance(script, bytes) assertion used by the test framework helper before calling ser_script, or explicitly require a bytes or byte-buffer input and use its byte length.
