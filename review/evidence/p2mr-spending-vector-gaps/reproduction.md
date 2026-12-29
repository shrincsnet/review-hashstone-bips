# Reproduction — Add missing P2MR spending vectors for non-empty scriptSig and depth-0 unknown leaf

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-0360/ref-impl/python/test_p2mr_vector_gaps.py`

## Cited source locations

- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:1456-1610` (`invalidSpending rows: 11 native P2MR spends, all empty scriptSig, no malleated-scriptSig expectation`) — FND-327011
- `bip-0360.mediawiki:219-221` (`P2MR is a native SegWit v2 output with a 32-byte witness program`) — FND-327011
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:1421-1448` (`0xfa OP_RETURN leaf spent only at depth 1 with a 33-byte control block`) — FND-327016
- `bip-0360.mediawiki:229-239` (`Control block 1+32m with m from 0; future leaf versions succeed without execution`) — FND-327016

## Suggested fix for FND-327011

Add one invalid row: an otherwise valid spend of the same output with a non-empty scriptSig, expecting the empty-scriptSig error, regenerated so only scriptSig differs.

## Suggested fix for FND-327016

Add the depth-zero version of the existing unexecuted-script case: same script, one-byte control block, expecting success.
