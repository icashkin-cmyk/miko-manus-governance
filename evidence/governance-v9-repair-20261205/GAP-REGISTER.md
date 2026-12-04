# GAP-REGISTER｜v9 證據補正

| GAP_ID | Related_AC | Related_Clause | Original_State | Evidence_Reference | Missing_Evidence | Root_Cause | Required_Action | Owner | Acceptance_Criteria | Result | Recovery |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GAP-001 | AC-03 | v9 §11.1 | UNKNOWN | independent-audit-v9.md §C | 缺逐條原文／修訂文／理由／測試／結果 | 既有 Revision Record 為摘要 | 建立完整 JSONL line mapping 與人讀索引 | Manus | v9→修正版每一變更及 UNCHANGED 均可直接讀回 | PASS | 保留舊 v9 與舊稽核；新證據獨立保存 |
| GAP-002 | AC-04 | v9 §6／§9.1 | UNKNOWN | independent-audit-v9.md §C | 缺完整命令、時間、Exit Code、stderr、Expected／Actual | 舊 stdout 只保存摘要 | 建立逐測試 records、stdout、stderr、exit-code、回復鏈 | Manus | 每個 Test ID 欄位完整且可重跑 | PASS | 保留舊 stdout 與失敗證據 |
| GAP-003 | AC-04 | v9 §5 | UNKNOWN | 04-rollback-test.stdout | 缺原始失敗到回復後行為證據 | rollback 只比 hash | 建立中途失敗、回復、讀回、行為測試 | Manus | 原始 FAIL 與回復後行為均有輸出 | PASS | 保留 rollback 舊證據 |
| GAP-004 | AC-02 | v9 §11.8 | CONFLICT | v9 §11.8 | 標題六層但列十狀態 | 前版沿用使用者原始矛盾 | 改標題並逐一定義十狀態 | Manus | 無未解的標題／數量矛盾 | PASS | 舊 v9 保留為歷史 |
| GAP-005 | AC-02 | v9 §11.2／§10 | UNKNOWN | v9 末行與要求不一致 | 主文件沒有流程鎖末行 | 修正版主文件最後一行固定格式，機器資料不插入 | Manus | 末行可讀且計數等於 claim ledger | PASS | 舊 v9 不覆寫 |
| GAP-006 | AC-02 | v9 §11.6 | UNKNOWN | independent-audit-v9.md §C | Writer 身分／範圍／衝突處理不足 | 僅引用「沿用唯一 Writer」 | 建立 Writer evidence 與正文條款 | Manus | Writer、範圍、前中後衝突流程可核對 | PASS | Writer 中斷即停相依寫入 |
| GAP-007 | AC-02 | v9 §11.3 | UNKNOWN | independent-audit-v9.md §C | 官方／高風險來源日期版本未逐項登錄 | 規則只有一般要求 | 建立 source-register，未知日期顯式 UNKNOWN | Manus | 每項來源欄位存在且日期不猜測 | PASS | 缺來源只標 NOT_READ／UNKNOWN |
| GAP-008 | AC-04 | v9 §6 | UNKNOWN | macOS find failure history | GNU `find -printf` 不相容 | 命令未先驗證 OS | 新測試只使用 macOS 相容命令並保留舊失敗 | Manus | 舊失敗保留；新命令可重現 | PASS | 不隱藏歷史 FAIL |
| GAP-009 | AC-04 | C1–C16 | NOT_RUN | historical C outputs | 缺原始 C 定義與適用範圍 | 舊證據只有輸出 | 建立 source inventory／mapping；無定義標 UNKNOWN_DEFINITION | Manus | C 與 AC 分離；歷史 C3 NOT_RUN 保留 | PASS | 未找到定義不編造測試 |
