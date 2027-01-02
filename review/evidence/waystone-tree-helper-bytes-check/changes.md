# Changes and sources — Add leaf-script bytes check to Waystone taproot_tree_helper

The Waystone helper passes the script straight to ser_script without the isinstance(script, bytes) check used in the test framework. A list fails late with a TypeError, and a non-bytes buffer view can hash with a mismatched CompactSize prefix. Adding the same assertion makes the helper consistent with its sibling.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360/ref-impl/python/p2mr.py` | tapleaf_hash now raises TypeError for any leaf script that is not a bytes object, and the negative tests cover lists, strings, memoryview and bytearray inputs. | [FND-397300](https://shrincs.review/findings/FND-397300/) |