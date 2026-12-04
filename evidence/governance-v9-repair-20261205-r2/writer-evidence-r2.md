# UNIQUE Writer Evidence r2

| Field | Actual value | Result |
|---|---|---|
| Writer ID | Manus session `GbBkTOKECwIjAZ25FXnZEU` | PASS |
| Environment | macOS device `61a1df5b-278a-40ad-8454-eb5808dc0ee2` | PASS |
| Local working branch | `manus-governance-v9-local` | VERIFIED |
| Remote target branch | `manus/governance-acceptance-hardening-v0.1.1` | VERIFIED |
| Repository | `icashkin-cmyk/miko-manus-governance` | VERIFIED |
| Write scope | only new r2 candidate/evidence/test files; old v8/v9/archive/frozen r1 read-only | PASS |
| Read scope | local files, remote candidate branch, old audit | PASS |
| Conflict check | local and remote identities recorded separately before write | PASS |
| Recovery | conflict stops write; no tool/account/path/Writer substitution | PASS |
