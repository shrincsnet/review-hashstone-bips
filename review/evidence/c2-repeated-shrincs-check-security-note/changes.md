# Changes and sources — Clarify in the 0xc2 BIP that repeated checks of one SHRINCS key consume separate stateful positions

Each 0xc2 check computes its own message, and an intervening OP_CODESEPARATOR changes codesep_pos, so two checks on one key sign two distinct messages. The BIP only warns generically that reusing a stateful position weakens the key. This PR adds a sentence making the per-check consumption explicit and pointing to the stateless form for extra checks.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-tapscript-c2.md` | Spell out in the Security section that repeated checks of one SHRINCS key with differing codesep_pos or hash_type are separate signings, each needing its own stateful position. | [FND-321993](https://shrincs.review/findings/FND-321993/) |