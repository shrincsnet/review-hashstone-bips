# Recorded evidence — Clarify in the 0xc2 BIP that repeated checks of one SHRINCS key consume separate stateful positions

Question: Should the 0xc2 Security section state that two signature checks on the same 48-byte SHRINCS key are separate signings whenever codesep_pos or hash_type differs, each needing its own state_ctr?

## FND-321993 — Two checks on one SHRINCS key need two state_ctr values

- Severity: **informational** · Reviews: 2
- Full record: [FND-321993](https://shrincs.review/findings/FND-321993/)

Each 0xc2 signature check computes its own msg, and an intervening OP_CODESEPARATOR changes codesep_pos, so two checks on one 48-byte SHRINCS key sign two distinct messages; the BIP only warns generically that reusing a stateful position weakens the key.

### What is happening

Checking one 48-byte SHRINCS key twice in a 0xc2 script with an intervening `OP_CODESEPARATOR` gives two different `codesep_pos` values, hence two distinct messages under one key in one transaction. A stateful signer must consume two positions, incrementing `state_ctr` between signatures. Incrementing once per transaction or input publishes two WOTS+C signatures from one one-time key.

### Why it matters

A signer consuming one fresh position per signature is safe, and a generic reuse warning exists, capping this at low. But that warning frames rollback across signings; the per-check consumption rule inside one script is never stated.
