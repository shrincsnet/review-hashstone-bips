# Changes and sources — Stop p2mr.py from passing vectors when asserts are stripped

p2mr.py checks derived leaf hashes, roots, scriptPubKeys, addresses and control blocks with assert statements. Under python -O they vanish, yet the script prints 16/16 passed and exits zero. Replace them with explicit raises.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360/ref-impl/python/p2mr.py` | Replaced the vector-comparison asserts in run_single_test with an explicit _check helper that raises AssertionError, so mismatches are caught even under python -O and still feed the existing failure tally and exit code. | [FND-195909](https://shrincs.review/findings/FND-195909/) |