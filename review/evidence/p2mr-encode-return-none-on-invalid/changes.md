# Changes and sources — Make p2mr.py encode return None for out-of-range witver and witprog

A witprog byte outside 0-255 makes convertbits return None, and encode concatenates it, raising TypeError. A witver of 32 or above or -33 or below raises IndexError in bech32_encode. Both should return None like the other invalid inputs.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-0360/ref-impl/python/p2mr.py` | encode now range-checks witver (0-16) and the convertbits result so invalid input returns None instead of raising IndexError or TypeError. | [FND-191324](https://shrincs.review/findings/FND-191324/) · [FND-197039](https://shrincs.review/findings/FND-197039/) |
| `bip-0360/ref-impl/python/p2mr.py` | Added negative_encode_tests covering witprog values 256 and -1 and witver 32, -33, 17 and -1, plus a valid round trip, and run it from BIP360_tests. | [FND-191324](https://shrincs.review/findings/FND-191324/) · [FND-197039](https://shrincs.review/findings/FND-197039/) |