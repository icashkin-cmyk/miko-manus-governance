# GAP-REGISTER r2

| GAP_ID | Related_AC | Original State | Direct finding | Required action | Acceptance | Result | Recovery |
|---|---|---|---|---|---|---|---|
| GAP-R2-001 | AC-03 | UNKNOWN | 165 mapping rows had both sides empty; all rows shared MAP-LINE-001 | generate non-empty unique-ID mapping and re-run coverage validator | zero empty rows; unique IDs; opcode coverage | NOT_RUN | old mapping retained; r2 new files only |
| GAP-R2-002 | AC-04 | UNKNOWN | most prior records had empty stdout/stderr and generic --all command | run each case via independent command and capture raw output | each R2 record has command, output, exit, expected, actual, evidence | NOT_RUN | preserve r1 evidence and audit FAIL |
| GAP-R2-003 | AC-05 | FAIL | R-024/final readback stale versus actual HEAD | no stale readback in candidate; external live readback after single push | local/remote HEAD and hash match at audit time | NOT_RUN | no reuse of old readback |
| GAP-R2-004 | AC-06 | FAIL | local branch and remote target branch conflated in Writer evidence | separate local and remote identities | both fields directly recorded | NOT_RUN | no branch renaming or force push |
