# Recorded evidence — Make p2mr.py tree and leaf helpers enforce the same structural checks

Question: Should every p2mr.py tree and leaf helper apply the same validation as compute_merkle_root (binary branches, depth at most 128, well-formed leaves), with negative tests covering each?

## FND-189131 — collect_leaf_hashes in p2mr.py accepts non-binary branches and depth over 128

- Severity: **low** · Reviews: 3
- Full record: [FND-189131](https://shrincs.review/findings/FND-189131/)

In bip-0360 ref-impl p2mr.py, collect_leaf_hashes (L284-298) recurses over any list without the len(tree)==2 or depth-128 checks enforced by compute_merkle_root (L96-119): ternary, unary, empty and depth-129 trees return leaf hashes where root computation raises ValueError.

### What is happening

This is about the BIP 360 reference implementation, not SHRINCS. `collect_leaf_hashes` (lines 284–298) iterates over every element of a list branch with no two-child check and no depth counter. On a three-child branch, a one-child branch, an empty branch and a 129-deep chain it returns the leaf hashes without error, while `compute_merkle_root` raises `ValueError` on each.

### Why it matters

Both test vector files in the repository use only well-formed two-child trees, so no correct input changes behaviour. Still, this helper accepts trees the rest of the file declares invalid, its only caller checks leaf hashes before root computation, and the negative structure tests never call it.

## FND-205955 — walk_script_tree_paths in p2mr.py accepts trees deeper than 128 without enforcing CONTROL_MAX_NODE_COUNT

- Severity: **low** · Reviews: 3
- Full record: [FND-205955](https://shrincs.review/findings/FND-205955/)

In bip-0360/ref-impl/python/p2mr.py (621d3bb8), walk_script_tree_paths (L301-313) tracks depth without checking depth >= CONTROL_MAX_NODE_COUNT (128). Depth-129 trees return 130 paths (including 129-bit paths) where compute_merkle_root raises ValueError; depth-1000 hits RecursionError.

### What is happening

This concerns the BIP 360 Python reference implementation, not SHRINCS. `walk_script_tree_paths` (lines 301–313) increments `depth` on every recursive branch to compute bit-encoded leaf paths (`path | (1 << depth)`), yet never checks `depth >= CONTROL_MAX_NODE_COUNT`. On a depth-129 chain, it returns 130 paths (including 129-bit paths) where `compute_merkle_root` raises `ValueError`; on depth 1000 it crashes with `RecursionError`.

### Why it matters

All 16 pinned test vectors have depth at most 2, and `collect_control_blocks` (lines 316–322) fails later inside `compute_control_block` on the depth-129 leaf, so consensus is unaffected (`low`). Still, direct callers receive invalid 129-bit paths, hit `RecursionError` on deep trees, and receive no protection from `negative_structure_tests` (lines 449–464).

## FND-198618 — p2mr.py negative tests omit walk_script_tree_paths and collect_control_blocks

- Severity: **informational** · Reviews: 4
- Full record: [FND-198618](https://shrincs.review/findings/FND-198618/)

In p2mr.py, negative_structure_tests calls only compute_merkle_root and compute_control_block (not on a ternary branch). walk_script_tree_paths and collect_control_blocks run only on 13 valid, binary, depth-at-most-2 vector trees, so the assert at line 308 is untested and removed under python -O.

### What is happening

This concerns only the BIP 360 Python file, not SHRINCS itself. No negative case calls walk_script_tree_paths or collect_control_blocks, and none calls compute_control_block on a ternary branch. Those helpers run only on the 13 valid, binary, depth-at-most-2 vector trees. walk_script_tree_paths checks a branch only with an assert at line 308, removed under python -O; on a ternary branch it returns paths for two leaves and omits the third without raising.

### Why it matters

Only that Python file is affected. If reused to build test vectors for other trees, these helpers are the first tree validation. Under python -O a malformed ternary tree yields incomplete paths with no error, and no negative test exercises collect_control_blocks on a malformed tree.

## FND-198878 — p2mr.py script-tree JSON parsing raises uncaught KeyError and TypeError

- Severity: **low** · Reviews: 4
- Full record: [FND-198878](https://shrincs.review/findings/FND-198878/)

In bip-0360 ref-impl p2mr.py, run_single_test catches only AssertionError (L430): a leaf missing a key or holding a non-string script or non-integer leafVersion raises KeyError/TypeError (L99-100, L287-288, L51, L87) and aborts BIP360_tests, with no pinned vector or negative-test coverage.

### What is happening

This is about the BIP 360 reference implementation, not SHRINCS. The answer is no: wrong-arity arrays fail the leaf-hash assertion at L377 and are caught, but a leaf missing `script` or `leafVersion`, a non-string `script`, a non-integer `leafVersion`, or a non-dict non-list node raises `KeyError`, `TypeError` or `ValueError` (lines 99-100, 287-288, 51, 87, 298). Those classes escape `run_single_test` and abort the vector loop; a vector missing `id` or `objective` raises `KeyError` before the `try`.

### Why it matters

Low. The code raises rather than returning a wrong hash; the defect is only in error reporting. The expected-error path handles only an internal pubkey or a null tree (lines 353-369); both vector files hold only string scripts and integer leaf versions; `negative_structure_tests` (lines 435-465) covers three shapes only. A malformed-leaf error vector cannot be expressed without crashing the run.

## FND-186316 — Construction helper rejects valid empty future-version leaves

- Severity: **low** · Reviews: 3
- Full record: [FND-186316](https://shrincs.review/findings/FND-186316/)

The P2MR reference helper rejects empty scripts, although the specified TapLeaf commitment permits zero-length scripts and future leaf versions execute successfully.

### What is happening

tapleaf_hash raises when script is empty at lines 85-86. The specification defines TapLeaf as version || compact_size(len(script)) || script and states future leaf versions must succeed, with no non-empty-script restriction (bip-0360.mediawiki lines 231 and 239).

### Why it matters

Verified low discrepancy under policy/severity.yaml, independently audited by google/gemini-4-hydrogen (refutation_risk=low).

Concrete reproduction and observed behavior: A depth-zero leaf {leafVersion: 0xfe, script: ""} has q = tagged_hash("TapLeaf", 0xfe || 0x00), control byte 0xff, and is valid under the future-leaf rule. The helper instead raises ValueError("tapleaf_hash: script is required").
