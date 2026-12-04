# MIKO Manus Governance 修正版候選｜Manus Self-Check

- 狀態：SELF_ACCEPTED；不是 INDEPENDENT_AUDIT。
- Candidate：v9-repaired-candidate-20261205
- Base HEAD before commit: 8e18cd242422fe7e34fa48fdd843a4114293d6a7
- Branch: manus-governance-v9-local → remote candidate branch on push
- Local test runner: `python3 tests/v9_repair_validation.py --all`
- Local regression: 24/24 PASS, runner Exit Code 0（證據：`runner-final-local.stdout`）。
- 歷史失敗：R-002 於 04:27:42、04:28:03 兩次 FAIL，均保留於 R-002-initial-fail.json、R-002-second-fail.json 與 R-002-failure-recovery.md。

| AC | Self-check result | Direct evidence | Remaining independent gate |
|---|---|---|---|
| AC-01 | PASS | R-001, R-017, R-020, R-021 | independent readback |
| AC-02 | PASS | R-002, R-003, R-009, R-013, R-015, R-016, R-022 | independent review |
| AC-03 | PASS | revision-record.jsonl (574 rows), revision-record.md, v9-to-repaired.diff | independent mapping check |
| AC-04 | PASS | R-007–R-023, raw stdout/stderr, test-records.json/md | independent reproducibility |
| AC-05 | PASS | R-024, remote-push.*, remote-readback.txt | independent remote readback |
| AC-06 | PASS | R-002, R-008, repaired header | independent prohibition check |
| AC-07 | PASS | prior independent-audit-v9.md, R-025 | independent counterexample search |

C1–C16：`UNKNOWN_DEFINITION`；歷史 C3：`NOT_RUN`，保留且不以 AC 測試替代。
Project Settings：NOT_SAVED。Runtime：NOT_VERIFIED。Merge：NOT_RUN。Release：NOT_RUN。main Push：NOT_RUN。

流程鎖：通過 10 項／降級 1 項／UNKNOWN 3 項
