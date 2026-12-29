# Reproduction — Add long-script and first-pair grouping vectors to BIP 360 construction tests

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360/ref-impl/python/p2mr.py`

## Cited source locations

- `bip-0360.mediawiki:229-231` (`Script Validation: control block length, leaf version, tapleaf hash with compact_size(size of s)`) — FND-315464
- `bip-0360/ref-impl/python/p2mr.py:59-88` (`get_compact_size, serialize_varbytes and tapleaf_hash`) — FND-315464
- `bip-0360/ref-impl/common/tests/data/p2mr_construction.json:1-303` (`construction vectors: 16 leaf scripts, longest 69 bytes`) — FND-315464
- `bip-0360/ref-impl/common/tests/data/p2mr_pqc_construction.json:1-252` (`second construction vector file: 13 leaf scripts, longest 69 bytes`) — FND-315464
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:1-1612` (`spending vectors: 154 tree scripts and 21 witness scripts, longest 34 bytes`) — FND-315464
- `bip-tapscript-c2/test-vectors.json:1-202` (`leaf 0xc2 vectors: 16 witnesses spend witness version 2 outputs, longest script 179 bytes`) — FND-315464
- `bip-0360/ref-impl/common/tests/data/p2mr_construction.json:1-303` — FND-316536
- `bip-0360/ref-impl/common/tests/data/p2mr_pqc_construction.json:1-252` — FND-316536
- `bip-0360/ref-impl/python/p2mr.py:83-483` — FND-316536
- `bip-0360.mediawiki:117-332` — FND-316536
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:4-1455` — FND-316536
- `bip-tapscript-c2.md:152-170` — FND-316536

## Suggested fix for FND-315464

Add construction vectors with leaf scripts of 252 and 253 bytes, with the expected leaf hash, root, address and control block, and one spending row that reveals a script of 253 bytes or more.

## Suggested fix for FND-316536

Keep the three scripts in order and pair leaves 0 and 1 in the alternative example. Update the expected root, output script, address and control blocks. Keep the leaf hashes unchanged.
