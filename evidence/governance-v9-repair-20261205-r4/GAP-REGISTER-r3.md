# GAP-REGISTER r3

| GAP_ID | Related_AC | Original_State | Required_Action | Acceptance | Result | Recovery |
|---|---|---|---|---|---|---|
| GAP-R3-001 | AC-03 | UNKNOWN | add direct original demand chain and explicit NONE_NOT_PRESENT markers | 12 demand rows and zero blank source/target values | NOT_RUN | preserve r2 mappings/audit |
| GAP-R3-002 | AC-04 | UNKNOWN | rerun 24 cases with per-case timestamps and evidence paths | every case has all required fields and raw paths | NOT_RUN | preserve r2 case records |
| GAP-R3-003 | AC-05 | UNKNOWN | independent audit fetches target ref detached and compares FETCH_HEAD/show/hash | target ref and candidate file hash direct match | NOT_RUN | no main/merge/release |
| GAP-R3-004 | AC-06 | UNKNOWN | separate writer branch/ref and independently inspect candidate ref identity | writer fields plus fetched target ref consistent | NOT_RUN | stop on mismatch |
