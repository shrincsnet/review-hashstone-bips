"""Invalid-spend checks for P2MR leaf versions other than 0xc0.

The valid 0xfa-leaf spends in p2mr_spending.json (control byte 0xfb) are
loaded and checked against the control block rules in BIP 360. Three
derived variants must each fail those rules:
  * one flipped bit in the Merkle path (root mismatch)
  * a 34-byte control block (length is not 1 + 32*m)
  * control byte 0xfa (the last bit of the control byte must be 1)

Run with: python3 test_p2mr_spending_leaf_versions.py
"""
import hashlib
import json
import os
import unittest

VECTORS = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", "common", "tests", "data", "p2mr_spending.json",
)


def tagged_hash(tag, data):
    t = hashlib.sha256(tag.encode()).digest()
    return hashlib.sha256(t + t + data).digest()


def compact_size(n):
    if n < 253:
        return bytes([n])
    if n <= 0xFFFF:
        return b"\xfd" + n.to_bytes(2, "little")
    return b"\xfe" + n.to_bytes(4, "little")


def control_block_ok(script, control_block, root):
    """Apply the BIP 360 control block checks (length, last bit, root)."""
    if len(control_block) < 1 or (len(control_block) - 1) % 32 != 0:
        return False
    if (len(control_block) - 1) // 32 > 128:
        return False
    if control_block[0] & 1 != 1:
        return False
    leaf_version = control_block[0] & 0xFE
    k = tagged_hash("TapLeaf", bytes([leaf_version]) + compact_size(len(script)) + script)
    path = control_block[1:]
    for j in range(0, len(path), 32):
        e = path[j:j + 32]
        k = tagged_hash("TapBranch", k + e if k < e else e + k)
    return k == root


def find_leaf_fa_spends(node, found):
    """Collect (script, control_block, root) for valid spends with control byte 0xfb."""
    if isinstance(node, dict):
        inter = node.get("intermediary")
        expected = node.get("expected")
        if isinstance(inter, dict) and isinstance(expected, dict):
            cb = inter.get("controlBlock")
            root = inter.get("merkleRoot")
            wit = expected.get("witness")
            if (cb and root and isinstance(wit, list) and len(wit) >= 2
                    and wit[-1] == cb and cb.startswith("fb")):
                found.append((bytes.fromhex(wit[-2]), bytes.fromhex(cb), bytes.fromhex(root)))
        for v in node.values():
            find_leaf_fa_spends(v, found)
    elif isinstance(node, list):
        for v in node:
            find_leaf_fa_spends(v, found)


class NonC0LeafVersionInvalidSpends(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(VECTORS) as f:
            data = json.load(f)
        cls.spends = []
        find_leaf_fa_spends(data, cls.spends)

    def test_found_valid_spends(self):
        self.assertGreaterEqual(len(self.spends), 1)
        for script, cb, root in self.spends:
            self.assertTrue(control_block_ok(script, cb, root))

    def test_flipped_merkle_path_bit_fails(self):
        tested = 0
        for script, cb, root in self.spends:
            if len(cb) < 33:
                continue
            bad = bytearray(cb)
            bad[1] ^= 0x01
            self.assertFalse(control_block_ok(script, bytes(bad), root))
            tested += 1
        self.assertGreaterEqual(tested, 1)

    def test_34_byte_control_block_fails(self):
        for script, cb, root in self.spends:
            bad = cb + b"\x00"
            self.assertEqual(len(bad) % 32, 2)
            self.assertFalse(control_block_ok(script, bad, root))

    def test_control_byte_0xfa_fails(self):
        for script, cb, root in self.spends:
            bad = bytes([0xFA]) + cb[1:]
            self.assertFalse(control_block_ok(script, bad, root))


if __name__ == "__main__":
    unittest.main()
