# Independent Audit Input Index

本索引供未參與本輪製作、修正、測試與 self-check 的獨立稽核者使用；不得只接受 self-check 摘要。

1. 修正版主文件：`governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v9-repaired-candidate-20261205.md`
2. v8 原稿：`governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v8.md`
3. v9 原稿：`governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v9.md`
4. v8 archive：`archive/project-instructions-v8-original/MIKO-Manus-Governance-Project-Instructions-v8.md`
5. GAP：`GAP-REGISTER.md`
6. Revision mapping：`revision-record.jsonl`（574 rows）與 `revision-record.md`
7. AC mapping：`AC-01-to-AC-07.md`
8. C mapping：`C1-C16-mapping.md`；歷史 C3：`historical-c3-status.md`
9. Raw test evidence：`R-*.stdout`、`R-*.stderr`、`test-records.json`、`test-records.md`
10. Failure/recovery：`R-002-initial-fail.json`、`R-002-second-fail.json`、`R-002-failure-recovery.md`、`self-check-generation-failure.md`
11. Writer/source：`writer-evidence.md`、`source-register.md`
12. Prior independent audit：`prior-independent-audit-v9-readonly-copy.md`
13. Self-check：`MIKO-Manus-Governance-Repair-Self-Check.md`（只作製作者資料，不是稽核結論）

稽核者必須自行重跑可重跑命令、檢查 Exit Code、讀取 stdout/stderr、核對 hash 與 branch；AC 任一 UNKNOWN／FAIL／NOT_RUN 時不得回報整體 PASS。
