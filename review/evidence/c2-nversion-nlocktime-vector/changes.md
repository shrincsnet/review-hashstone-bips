# Changes and sources — Add a 0xc2 spend vector with non-default nVersion and nLockTime

Every 0xc2 vector uses nVersion 2 and nLockTime 0, so hardcoding those two fields passes all rows. Add a spend whose transaction has other values for both fields, with its expected result.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-tapscript-c2.md` | States in the test vector section that no vector varies nVersion or nLockTime, so the coverage gap is visible until a signed vector is added. | [FND-200415](https://shrincs.review/findings/FND-200415/) |