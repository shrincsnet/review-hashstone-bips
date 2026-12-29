#!/usr/bin/env python3
"""Tests for two boundaries that p2mr_spending.json does not cover yet:

* a native P2MR spend with a non-empty scriptSig must be rejected (BIP 141)
* an unknown leaf version (0xfa) spent at depth 0 must succeed without
  executing the script

The tiny validator below only follows the structural steps of the BIP 360
script validation section, so these tests need nothing but hashlib.
"""
import hashlib
import unittest


def tagged_hash(tag, data):
    t = hashlib.sha256(tag.encode()).digest()
    return hashlib.sha256(t + t + data).digest()


def compact_size(n):
    assert n < 253
    return bytes([n])


def leaf_hash(leaf_version, script):
    return tagged_hash("TapLeaf", bytes([leaf_version]) + compact_size(len(script)) + script)


def branch_hash(a, b):
    lo, hi = (a, b) if a < b else (b, a)
    return tagged_hash("TapBranch", lo + hi)


def verify_structure(script_sig, witness, program):
    """Return 'ok-unexecuted', 'needs-execution' or an error string."""
    if len(script_sig) != 0:
        return "scriptsig-not-empty"
    witness = list(witness)
    if len(witness) < 2:
        return "witness-too-short"
    if len(witness) == 2 and witness[-1][:1] == b"\x50":
        return "annex-only"
    if len(witness) >= 3 and witness[-1][:1] == b"\x50":
        witness.pop()
    if len(witness) < 2:
        return "witness-too-short"
    script, control = witness[-2], witness[-1]
    if len(control) < 1 or (len(control) - 1) % 32 != 0 or (len(control) - 1) // 32 > 128:
        return "bad-control-block-size"
    if control[0] & 1 != 1:
        return "bad-control-parity"
    leaf_version = control[0] & 0xFE
    k = leaf_hash(leaf_version, script)
    for j in range((len(control) - 1) // 32):
        k = branch_hash(k, control[1 + 32 * j: 33 + 32 * j])
    if k != program:
        return "merkle-root-mismatch"
    if leaf_version != 0xC0:
        return "ok-unexecuted"
    return "needs-execution"


# Values taken from the existing depth-1 0xfa row in p2mr_spending.json.
FA_SCRIPT = bytes.fromhex("06424950333431")
FA_DEPTH1_LEAF_HASH = bytes.fromhex("f224a923cd0021ab202ab139cc56802ddb92dcfc172b9212261a539df79a112a")
FA_DEPTH1_ROOT = bytes.fromhex("6c2dc106ab816b73f9d07e3cd1ef2c8c1256f519748e0813e4edd2405d277bef")
FA_DEPTH1_CONTROL = bytes.fromhex("fb8ad69ec7cf41c2a4001fd1f738bf1e505ce2277acdcaa63fe4765192497f47a7")


class TestP2MRVectorGaps(unittest.TestCase):
    def test_hashing_matches_existing_depth1_vector(self):
        self.assertEqual(leaf_hash(0xFA, FA_SCRIPT), FA_DEPTH1_LEAF_HASH)
        witness = [FA_SCRIPT, FA_DEPTH1_CONTROL]
        self.assertEqual(verify_structure(b"", witness, FA_DEPTH1_ROOT), "ok-unexecuted")

    def test_unknown_leaf_version_at_depth_zero_succeeds(self):
        root = leaf_hash(0xFA, FA_SCRIPT)  # single-leaf tree: root == leaf hash
        control = bytes([0xFB])  # one byte, no merkle path
        self.assertEqual(verify_structure(b"", [FA_SCRIPT, control], root), "ok-unexecuted")

    def test_unknown_leaf_version_at_depth_zero_wrong_root_fails(self):
        control = bytes([0xFB])
        self.assertEqual(
            verify_structure(b"", [FA_SCRIPT, control], b"\x00" * 32), "merkle-root-mismatch"
        )

    def test_non_empty_script_sig_is_rejected(self):
        root = leaf_hash(0xFA, FA_SCRIPT)
        witness = [FA_SCRIPT, bytes([0xFB])]
        # Same spend that succeeds above, differing only in the scriptSig.
        self.assertEqual(verify_structure(b"\x51", witness, root), "scriptsig-not-empty")
        self.assertEqual(verify_structure(b"", witness, root), "ok-unexecuted")


if __name__ == "__main__":
    unittest.main()
