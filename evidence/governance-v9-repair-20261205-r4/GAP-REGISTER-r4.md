# GAP-REGISTER r4

| GAP_ID | Related_AC | Original_State | Required_Action | Acceptance | Result | Recovery |
|---|---|---|---|---|---|---|
| GAP-R4-001 | AC-04 | FAIL | portable per-case bundle with 24 raw records and logical evidence keys | 24/24 bundle records readable and complete; no aggregate substitution | NOT_RUN | preserve r3 FAIL and raw files |
| GAP-R4-002 | AC-05 | UNKNOWN | external final commit Git bundle for no-origin audit | bundle verify/fetch/show/hash all pass | NOT_RUN | preserve r3 remote readback |
| GAP-R4-003 | AC-06 | UNKNOWN | bundle-backed candidate identity plus separated Writer evidence | commit/ref/scope evidence directly inspectable | NOT_RUN | stop on mismatch |
