# Validation — Add missing BIP 360 spending vectors for non-P2MR OP_2 outputs and depth-0 empty signature

- Command: `(cd bip-0360/ref-impl/python && python3 p2mr.py) && (cd bip-p521-schnorr && python3 reference.py)`
- Result: `(cd bip-0360/ref-impl/python && python3 p2mr.py) && (cd bip-p521-schnorr && python3 reference.py)` passed (exit 0).
