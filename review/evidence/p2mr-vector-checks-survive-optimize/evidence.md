# Recorded evidence — Stop p2mr.py from passing vectors when asserts are stripped

Question: Should p2mr.py refuse to report success when run with python -O, or use explicit checks instead of assert for vector comparisons?

## FND-195909 — The BIP 360 reference p2mr.py checks test vectors with asserts that python -O removes

- Severity: **informational** · Reviews: 3
- Full record: [FND-195909](https://shrincs.review/findings/FND-195909/)

p2mr.py compares each derived leaf hash, Merkle root, scriptPubKey, address and control block with assert statements; under python -O or PYTHONOPTIMIZE they vanish, yet the script prints 16/16 passed and exits zero. Its usage says python -m p2mr; the repository CI runs no Python.

### What is happening

Every comparison in the vector runner is an `assert` statement, including the leaf-hash, Merkle-root, scriptPubKey, address and control-block checks. Python removes assert statements when run with `-O` or with `PYTHONOPTIMIZE` set. In that mode each row falls through to the success print and returns true, so the script reports all 16 rows passed and exits zero although it compared nothing. The file has no `__debug__` guard; its three malformed-tree checks were already rewritten to raise explicitly, but the vector asserts were not.

### Why it matters

A reader who runs the reference test under `-O` sees the same "16/16 passed" output as a real run, so a mismatch in the reference would go unnoticed. This is a weakness of the reference test only, not of the address or control-block rules.
