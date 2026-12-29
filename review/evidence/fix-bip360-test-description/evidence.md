# Recorded evidence — Correct BIP 360 description of Python tests and signed-spend vectors

Question: Should BIP 360 stop claiming that its Python implementation tests a secp256k1-signed P2MR spend, and instead name the fixture that holds the signed-spend vectors?

## FND-311011 — BIP 360 says a test of its Python implementation spends P2MR with a secp256k1 signature; p2mr.py has none

- Severity: **informational** · Reviews: 2
- Full record: [FND-311011](https://shrincs.review/findings/FND-311011/)

bip-0360.mediawiki L332 says one test of the Python implementation spends a P2MR output with a secp256k1 signature. The pinned python directory holds only p2mr.py, which builds outputs and control blocks and never signs, never forms a signature message and never reads p2mr_spending.json.

### What is happening

This concerns the BIP 360 document and its reference code in the Hashstone BIP drafts, not SHRINCS itself. The linked Python directory holds one file, p2mr.py. It builds leaf hashes, Merkle roots, scriptPubKeys, addresses and control blocks and replays the two construction vector files; it never signs, never forms a signature message and never spends an output. The changelog (line 404) and the file's docstring both call it construction only. The signed spends that line 332 describes exist only in p2mr_spending.json, which the BIP never names and no Python code reads.

### Why it matters

A reader who follows line 332 to learn how a signed P2MR spend is built finds no such code, and is not pointed at the fixture that has it. The spending side then has no reference the text admits to.
