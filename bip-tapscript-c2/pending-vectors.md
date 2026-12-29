# Leaf 0xc2: vector cases still to be generated

These cases are not covered by `test-vectors.json` yet. They need real
signatures, so the rows must be produced with the reference implementation
and then added to the vector file. Opcode bytes used below:

| Opcode | Byte |
|---|---|
| OP_0 | 00 |
| OP_1 | 51 |
| OP_IF | 63 |
| OP_NOTIF | 64 |
| OP_ENDIF | 68 |
| OP_EQUAL | 87 |
| OP_CODESEPARATOR | ab |
| OP_CHECKSIG | ac |
| OP_CHECKLOCKTIMEVERIFY | b1 |
| OP_CHECKSEQUENCEVERIFY | b2 |

## 1. Empty vector pushed by an unsatisfied OP_CHECKSIG

Every current row that hits an unsatisfied OP_CHECKSIG reads the result only
as a number, so pushing a single `00` byte instead of the empty vector goes
unnoticed.

- Leaf: `<pk> ac 64 51 68` (`<pk> OP_CHECKSIG OP_NOTIF OP_1 OP_ENDIF`), spent
  with an empty signature. Expected: success.
- Alternative leaf: `<pk> ac 00 87` (`<pk> OP_CHECKSIG OP_0 OP_EQUAL`), spent with an
  empty signature. Expected: success. An interpreter that pushes `00` leaves a
  false result here and fails.

## 2. Timelock opcodes (set both flags, use a non-zero lock time / sequence)

For each of OP_CHECKLOCKTIMEVERIFY (`b1`) and OP_CHECKSEQUENCEVERIFY (`b2`),
in a leaf like `<n> <opcode> 75 51` (opcode, OP_DROP, OP_1):

- satisfied operand: success
- unsatisfied operand: failure
- 5-byte operand that is satisfied: success
- 6-byte operand: failure (number too long)

## 3. OP_CODESEPARATOR position

- Unexecuted separator: `51 63 ab 68 <pk> ac`. The separator sits in a branch
  that is not taken, so the signature commits to position `0xffffffff`.
  Expected: success when signed that way, failure when signed at the
  separator's position.
- Two executed separators: `ab ab <pk> ac`. The signature commits to the
  position of the second one. Expected: success when signed there, failure
  when signed at the first separator or as if none executed.

A static-counting implementation must fail at least one row in group 3, and a
plain-zero-byte implementation must fail the rows in group 1.
