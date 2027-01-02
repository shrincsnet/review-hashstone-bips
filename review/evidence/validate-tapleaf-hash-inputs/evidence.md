# Recorded evidence — Validate script and leaf version types in p2mr.py tapleaf_hash

Question: Should tapleaf_hash in the P2MR Python reference implementation reject non-bytes scripts and leaf versions outside the integer range 0..255, as the Waystone pseudocode does via bytes([v])?

## FND-385902 — p2mr.py tapleaf_hash silently masks leaf_version and lacks range/type validation

- Severity: **low** · Reviews: 3
- Full record: [FND-385902](https://shrincs.review/findings/FND-385902/)

bip-waystone calls bytes([v]), which raises ValueError for v<0 or >255. p2mr.py masks tapleaf_ver & 0xfe, silently aliasing -62 to 0xc2, 256 to 0x00 and valid odd 0xc3 to 0xc2; non-bytes scripts raise TypeError late. Add explicit int 0..255 and bytes validation before hashing.

### What is happening

Masking with `& 0xfe` maps every integer into 0..254 instead of rejecting out-of-range inputs. Direct tests: -62 and 195 both hashed as `0xc2`; 256 hashed as `0x00`; -1 and 511 hashed as `0xfe`; valid odd `0xc3` became `0xc2`; all succeeded. Python `bytes([-62])` and `bytes([256])` raise `ValueError`. Non-bytes scripts (`str`, `list`) raise `TypeError` only later in `serialize_varbytes`, while empty/falsy scripts raise a different `ValueError`.

### Why it matters

Differential/PSBT fuzzing against the Waystone helper sees different outcomes: malformed leaf versions that should fail fast instead hash a different version, and silent aliasing can look like agreement. It also mis-hashes valid odd P2MR leaf versions. This is a reference-helper defect, not a node consensus break.
