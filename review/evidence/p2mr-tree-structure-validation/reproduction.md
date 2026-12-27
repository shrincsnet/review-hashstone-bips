# Reproduction — Make p2mr.py tree and leaf helpers enforce the same structural checks

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360/ref-impl/python/p2mr.py`

## Cited source locations

- `bip-0360/ref-impl/python/p2mr.py:284-298` (`collect_leaf_hashes`) — FND-189131
- `bip-0360/ref-impl/python/p2mr.py:96-119` (`compute_merkle_root`) — FND-189131
- `bip-0360/ref-impl/python/p2mr.py:301-313` (`walk_script_tree_paths`) — FND-189131
- `bip-0360/ref-impl/python/p2mr.py:371-390` (`run_single_test`) — FND-189131
- `bip-0360/ref-impl/python/p2mr.py:435-465` (`negative_structure_tests`) — FND-189131
- `bip-0360/ref-impl/python/p2mr.py:26-29` (`CONTROL_MAX_NODE_COUNT`) — FND-189131
- `bip-0360.mediawiki:229-238` (`Script Validation control block length and Merkle path`) — FND-189131
- `bip-0360/ref-impl/python/p2mr.py:301-313` (`walk_script_tree_paths`) — FND-205955
- `bip-0360/ref-impl/python/p2mr.py:26-29` (`CONTROL_MAX_NODE_COUNT`) — FND-205955
- `bip-0360/ref-impl/python/p2mr.py:96-119` (`compute_merkle_root`) — FND-205955
- `bip-0360/ref-impl/python/p2mr.py:316-322` (`collect_control_blocks`) — FND-205955
- `bip-0360/ref-impl/python/p2mr.py:449-464` (`negative_structure_tests`) — FND-205955
- `bip-0360.mediawiki:229-231` (`Script Validation control block max depth 128`) — FND-205955
- `bip-0360/ref-impl/python/p2mr.py:301-322` — FND-198618
- `bip-0360/ref-impl/python/p2mr.py:345-432` — FND-198618
- `bip-0360/ref-impl/python/p2mr.py:435-465` — FND-198618
- `bip-0360/ref-impl/common/tests/data/p2mr_construction.json:1-303` — FND-198618
- `bip-0360/ref-impl/common/tests/data/p2mr_pqc_construction.json:1-252` — FND-198618
- `bip-0360/ref-impl/python/p2mr.py:96-119` (`compute_merkle_root`) — FND-198878
- `bip-0360/ref-impl/python/p2mr.py:284-298` (`collect_leaf_hashes`) — FND-198878
- `bip-0360/ref-impl/python/p2mr.py:345-432` (`run_single_test`) — FND-198878
- `bip-0360/ref-impl/python/p2mr.py:49-56` (`h2b, s2w`) — FND-198878
- `bip-0360/ref-impl/python/p2mr.py:83-88` (`tapleaf_hash`) — FND-198878
- `bip-0360/ref-impl/python/p2mr.py:468-483` (`BIP360_tests`) — FND-198878
- `bip-0360/ref-impl/common/tests/data/p2mr_construction.json` (`pinned construction vector suite`) — FND-198878
- `bip-0360/ref-impl/common/tests/data/p2mr_pqc_construction.json` (`pinned construction vector suite`) — FND-198878
- `bip-0360/ref-impl/python/p2mr.py:83-88` (`tapleaf_hash`) — FND-186316
- `bip-0360.mediawiki:231` (`bip-0360`) — FND-186316

## Suggested fix for FND-189131

Pass a depth argument through `collect_leaf_hashes`, reject branches without exactly two children and leaves at depth 128 or more, and call the helper in the negative structure tests.

## Suggested fix for FND-205955

Reject `depth >= CONTROL_MAX_NODE_COUNT` with `ValueError` in `walk_script_tree_paths` (matching `compute_merkle_root` lines 107–111) and test it on the depth-129 chain in `negative_structure_tests`.

## Suggested fix for FND-198618

Add negative cases calling walk_script_tree_paths, collect_control_blocks and compute_control_block on a ternary branch and expect an exception, plus walk_script_tree_paths and collect_control_blocks on a depth-129 tree. Replace the line 308 assert with an explicit ValueError raise so it remains under python -O.

## Suggested fix for FND-198878

Require both leaf keys, a string `script` and an even integer `leafVersion`, raising the `ValueError` used for malformed nodes; then catch `ValueError`, `KeyError` and `TypeError` around the per-vector derivation, or add malformed-leaf error vectors that assert those raises. Move the metadata lookup inside the `try`.

## Suggested fix for FND-186316

Enforce explicit validation or error propagation at the affected boundary instead of silently truncating, discarding errors, or continuing with invalid state, and add a targeted regression test covering this exact input.
