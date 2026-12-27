# Recorded evidence — Fix input parsing in the P-521 libsecp521r1_verify.c harness

Question: Should libsecp521r1_verify.c reject malformed hex and read full-length records instead of silently truncating or splitting tokens?

## FND-186344 — Hex verifier input parser silently truncates and accepts malformed tokens

- Severity: **low** · Reviews: 3
- Full record: [FND-186344](https://shrincs.review/findings/FND-186344/)

The helper floors odd hex lengths and ignores sscanf failure, so malformed tokens can be silently truncated or converted from indeterminate data before verification.

### What is happening

Line 10 computes strlen(h)/2, discarding any odd trailing character. Line 11 ignores sscanf's return value and copies uninitialized v when no hexadecimal conversion occurs. Lines 19-22 check decoded byte counts but never validate textual length or conversion success.

### Why it matters

Verified low impl-bug under policy/severity.yaml, independently audited by google/gemini-4-hydrogen (refutation_risk=low).

Reproduction: The exact helper maps 'abf' to one byte ab; 'ab'*66+'f' still returns 66 bytes and consumes only 132 of 133 characters; 'cd'*132+'f' still returns 132 bytes. A fixed-width token beginning 'gg' makes sscanf return 0, then line 11 reads indeterminate v.

## FND-195102 — bip-p521-schnorr libsecp521r1_verify.c splits messages of 500 or more bytes across scanf tokens

- Severity: **low** · Reviews: 3
- Full record: [FND-195102](https://shrincs.review/findings/FND-195102/)

bip-p521-schnorr.md specifies arbitrary-length messages, yet libsecp521r1_verify.c reads stdin with scanf("%999s %999s %999s") into 1000-byte buffers, splitting any message >= 500 bytes across tokens and shifting subsequent verdicts without failing differential.py's line-count check.

### What is happening

This issue concerns the P-521 Schnorr specification's C differential verification helper rather than SHRINCS itself. In bip-p521-schnorr/libsecp521r1_verify.c, lines 15-18 allocate 1000-character token buffers and 500-byte decoded buffers and read standard input in a loop using scanf with three 999-character string specifiers. Any message of 500 or more bytes encodes to at least 1,000 hexadecimal characters, so the second specifier stops after 999 characters and the third specifier reads the leftover message tail instead of the signature, outputting 0 and leaving the real signature unread to shift every following line.

### Why it matters

For a single 500-byte to 1,498-byte message followed by valid short-message lines, the leftover tokens add one or two extra fields without completing an extra triple, so libsecp521r1_verify.c still prints the exact number of output lines that bip-p521-schnorr/differential.py line 74 expects while falsely rejecting both the long-message case and every subsequent shifted line. Bitcoin transaction verification hashes messages to 32 bytes first and is unaffected.
