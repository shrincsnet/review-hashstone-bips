# Reproduction — Validate script and leaf version types in p2mr.py tapleaf_hash

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360/ref-impl/python/p2mr.py`

## Cited source locations

- `bip-waystone.md:115-119` (`taproot_tree_helper hashes bytes([leaf_version]) + ser_script(script); bytes([v]) enforces 0..255`) — FND-385902
- `bip-0360/ref-impl/python/p2mr.py:83-88` (`tapleaf_hash masks tapleaf_ver & 0xfe; checks only falsy script then two-arg serialize_varbytes`) — FND-385902
- `bip-0360/ref-impl/python/p2mr.py:59-77` (`get_compact_size/serialize_varbytes: len(b) and bytes concatenation cause late TypeError for non-byt`) — FND-385902

## Suggested fix for FND-385902

Validate `tapleaf_hash` inputs: require `script` to be bytes-like and `tapleaf_ver` an int in 0..255, raising otherwise; hash the full byte for P2MR instead of masking `& 0xfe` (or separate Taproot from Waystone encoding).
