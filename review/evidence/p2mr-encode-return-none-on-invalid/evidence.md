# Recorded evidence — Make p2mr.py encode return None for out-of-range witver and witprog

Question: Should p2mr.py encode return None, as decode does, for out-of-range witness versions and program bytes instead of raising IndexError or TypeError?

## FND-191324 — p2mr.py encode raises TypeError on witprog values outside 0-255 instead of returning None

- Severity: **low** · Reviews: 4
- Full record: [FND-191324](https://shrincs.review/findings/FND-191324/)

Yes: convertbits returns None for a witprog element below 0 or above 255, and encode concatenates that None unchecked, raising TypeError. Other invalid encode inputs return None through the decode round trip, so the error convention is inconsistent.

### What is happening

This is about the BIP 360 Python reference code, not SHRINCS
itself. A witprog list holding a value below 0 or above 255 makes
convertbits return None, and joining a list to None raises
TypeError. So this invalid input crashes, while other invalid
inputs, such as a witness version above 16, return None.

### Why it matters

Only a little. No valid program is affected, the one internal
caller always passes real bytes, and nothing silently makes a
wrong address. But this is reference code meant to be copied, and
a caller trusting the None-for-invalid convention gets an
unhandled crash instead.

## FND-197039 — p2mr.py encode raises IndexError when witver is 32 or above or -33 or below instead of returning None

- Severity: **low** · Reviews: 4
- Full record: [FND-197039](https://shrincs.review/findings/FND-197039/)

No for most cases: witver 17-31 and -1 to -32, and witprog lengths 0, 1 and 41+, return None via decode (L258-259, checksum L221-223, L256-257). But witver 32 and above or -33 and below raises IndexError at L204, where bech32_encode indexes the 32-character BECH32_CHARSET with the unchecked witver.

### What is happening

encode raises an unhandled IndexError instead of returning None for a witness version outside the charset range -32..31. Witness versions 17 to 31 return None at decode L258-259; witprog lengths 0, 1 and 41 and above return None at L256-257.

### Why it matters

Low: the Python reference code is offered for implementers to copy, and its own convention returns None for invalid input; an out-of-charset witness version aborts address construction with an exception instead. No valid witness version is affected and consensus is untouched.
