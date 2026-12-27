# Recorded evidence — Add a 0xc2 spend vector with non-default nVersion and nLockTime

Question: Should at least one 0xc2 vector use a transaction version other than 2 and a nonzero lock time so the signature-message fields are pinned?

## FND-200415 — Every shared 0xc2 vector uses nVersion 2 and nLockTime 0, leaving both signature-message fields untested

- Severity: **informational** · Reviews: 3
- Full record: [FND-200415](https://shrincs.review/findings/FND-200415/)

All 200 rows of bip-tapscript-c2/test-vectors.json (134 c2/), all 168 of pq_script_assets.json (86 c2/) and all 14 transactions of p2mr_spending.json carry nVersion 2 and nLockTime 0; the other pinned banks hold no transaction. Hardcoding those two SigMsg fields passes every row.

### What is happening

All 200 rows of bip-tapscript-c2/test-vectors.json and all 168 rows of pq_script_assets.json use version 2 and lock time 0, as do the 14 transactions of the P2MR spending bank; the other banks hold no transaction. No published case varies either field, so the two four-byte values in the signature message are never distinguished from constants.

### Why it matters

No published result is wrong. But a verifier that ignores the transaction's version and lock time and substitutes 2 and 0 would reproduce every one of the 392 rows while diverging from the specified message on any transaction with another version or a non-zero lock time.
