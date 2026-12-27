# Changes and sources — Fix input parsing in the P-521 libsecp521r1_verify.c harness

The helper floors odd-length hex and ignores sscanf failures. The scanf call with 1000-byte buffers splits messages of 500 bytes or more across tokens, silently shifting later verdicts. Read whole lines dynamically and fail explicitly on malformed input.

| File | Reason | Findings |
| --- | --- | --- |
| `bip-p521-schnorr/libsecp521r1_verify.c` | Read whole lines with getline into heap buffers sized to each field, and exit with an error on odd-length or non-hex tokens or lines without exactly three fields. | [FND-186344](https://shrincs.review/findings/FND-186344/) · [FND-195102](https://shrincs.review/findings/FND-195102/) |
| `bip-p521-schnorr/differential.py` | Sample 500- and 1000-byte messages, report a clear error on misaligned output, and check that malformed lines make the verifier fail. | [FND-186344](https://shrincs.review/findings/FND-186344/) · [FND-195102](https://shrincs.review/findings/FND-195102/) |