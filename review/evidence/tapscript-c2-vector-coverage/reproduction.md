# Reproduction — Add empty-vector, timelock and OP_CODESEPARATOR vectors for leaf version 0xc2

Pinned source commit: `621d3bb8e3ccf8643a1313177a997361cb538d52` (`bitcoin-hashstone/bips`).

## Files changed

- `bip-tapscript-c2/pending-vectors.md`

## Cited source locations

- `bip-tapscript-c2.md:143-145` (`number operands, and the OP_IF and OP_NOTIF operand rule`) — FND-315785
- `bip-tapscript-c2.md:179-194` (`what the signature opcodes push, and the empty-signature step of the check`) — FND-315785
- `bip-tapscript-c2/test-vectors.json:1-202` (`the 200 leaf 0xc2 rows; row i (0-based) is on line i + 2`) — FND-315785
- `bip-tapscript-c2.md:132-145` (`every other opcode has BIP342's definition; the 4-byte and 5-byte number limits kept in leaf version`) — FND-315942
- `bip-tapscript-c2/test-vectors.json:1-202` (`the 200 rows; row i (0-based) is on line i + 2`) — FND-315942
- `bip-tapscript-c2.md:239-241` (`codesep_pos is the last executed OP_CODESEPARATOR position or 0xffffffff`) — FND-316957
- `bip-0360/ref-impl/common/tests/data/p2mr_spending.json:49-54` (`Representative spending leaf scripts are push32 OP_CHECKSIG only`) — FND-316957
- `bip-tapscript-c2/test-vectors.json:21-22` (`Only SHRINCS separator cases: signed at position 0 and negative without it`) — FND-316957
- `bip-tapscript-c2/test-vectors.json:130-131` (`Only P-521 separator cases: signed at position 0 and negative as if none`) — FND-316957
- `bip-tapscript-c2.md:510-517` (`Vector groups c2 134, p521 50 including OP_CODESEPARATOR, p2mr 16`) — FND-316957

## Suggested fix for FND-315785

Add a valid row that spends `<pk> OP_CHECKSIG OP_NOTIF OP_1 OP_ENDIF`, or `<pk> OP_CHECKSIG OP_0 OP_EQUAL`, with an empty signature.

## Suggested fix for FND-315942

Add rows for each timelock opcode in a 0xc2 leaf: satisfied, unsatisfied, with a 5-byte operand, and failing with a 6-byte operand.

## Suggested fix for FND-316957

Add two small vectors: a separator inside an unexecuted OP_IF branch
signed as if none executed, and a leaf with two executed separators
signed at the second position.
