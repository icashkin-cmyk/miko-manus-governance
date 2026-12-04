# FEATURE_SAVE_GATE v8｜候選治理規則

- Rule ID：`FEATURE_SAVE_GATE`
- Priority：`MANDATORY`
- Enforcement：`HARD GATE`
- Scope：本 Project Scope 內所有具有多個獨立功能的開發、修改、整合、測試及交付任務。
- 狀態：`CANDIDATE`
- 正式採用：`NOT_ADOPTED`
- Runtime：`NOT_VERIFIED`

本規則要求每個獨立功能依序完成「功能完成 → 測試 PASS → 核對 → 立即存檔 → 讀回 → 一致性比對」，只有 `FEATURE_SAVED` 才能解鎖同一多功能序列中依賴目前功能的下一功能。`UNKNOWN`、`NOT_RUN`、`BLOCKED`、FAIL、保存失敗、讀回失敗、內容不一致或版本不明均不得升格為 PASS。

本規則不鎖住不相依且安全的工作，不取代 Task AC、回歸、E2E、必要獨立稽核，也不等於正式採用、Git commit、Push、CI、Merge、Release 或 Runtime 生效。
