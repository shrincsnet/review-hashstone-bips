# Recorded evidence — Add mixed-case HRP invalid test vector for 32-byte v2 addresses in BIP 350

Question: Should BIP 350 include an invalid test vector with a mixed-case HRP and uniform-case data part, so decoders that only check case in the data part are caught?

## FND-378623 — BIP 350 test vectors omit a mixed-case HRP row for 32-byte v2 addresses

- Severity: **informational** · Reviews: 2
- Full record: [FND-378623](https://shrincs.review/findings/FND-378623/)

BIP 350 calls mixed-case addresses invalid, but its only mixed-case vector keeps the HRP lowercase and mixes case in the data part. A decoder that lowercases the HRP and checks only data case passes all 44 vectors yet accepts a mixed-case-HRP 32-byte v2 address; pinned decoders reject it.

### What is happening

This is about the BIP 350 test vectors, not SHRINCS itself. The only mixed-case row keeps the HRP lowercase and mixes case in the data part. No vector mixes case in the HRP while keeping the data part uniform. A decoder that lowercases the HRP separately and checks mixed case only on the data part passes all 44 listed valid and invalid vectors, yet accepts a version-2 address with a mixed-case HRP and 32-byte program.

### Why it matters

A wallet or test harness that relies on the listed vectors can pass while accepting an address the text says is invalid. The text is clear and the pinned decoders check the whole string, so no pinned implementation is shown wrong. The gap is informational: it leaves a specified case rule untested for mixed-case HRPs.
