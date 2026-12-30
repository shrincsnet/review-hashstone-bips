# Reproduction — Fix bech32 empty-data handling in p2mr.py and correct contradictory construction test vector

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360/ref-impl/common/tests/data/p2mr_construction.json`
- `bip-0360/ref-impl/python/p2mr.py`

## Cited source locations

- `bip-0360/ref-impl/python/p2mr.py:159-225` (`sipa/bech32 BIP-0350 citation, bech32_create_checksum rejecting empty data=[], and bech32_decode ret`) — FND-340120
- `bip-0360/ref-impl/python/p2mr.py:350-369` (`has_internal_pubkey vector test omitting assert v['script_pubkey'] is None on Vector 0`) — FND-340120
- `bip-0360/ref-impl/common/tests/data/p2mr_construction.json:4-20` (`p2mr_misuse_v2_witness_version_with_pubkey_error specifying both expected.scriptPubKey and expected.`) — FND-340120

## Suggested fix for FND-340120

Remove `if not data: raise ValueError(...)` from `bech32_create_checksum` so `bech32_decode` and `bech32_encode` round-trip all 14 BIP-0173/BIP-0350 vectors, set `expected.scriptPubKey` to `null` in `p2mr_construction.json` Vector 0, and add `assert v["script_pubkey"] is None` in `p2mr.py` line 356.
