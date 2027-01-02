# Proposal & Decision Index — `bitcoin-hashstone/bips`

| Bucket | Slug | Severity | Findings | Title / Question | Rationale |
| --- | --- | --- | --- | --- | --- |
| `draft_pr` | `waystone-tree-helper-bytes-check` | low | FND-397300 | Add leaf-script bytes check to Waystone taproot_tree_helper | The finding proposes a specific one-line fix in one file that can be tested on its own. It is unrelated to the vector gap, so it gets its own PR. |
| `draft_pr` | `bip350-v2-nonzero-padding-vector` | informational | FND-393823 | Add witness v2 non-zero padding invalid vector to BIP 350 | This is a single, unambiguous vector addition, independently verifiable with a unit test. It is the only finding about BIP 350 vectors. |
