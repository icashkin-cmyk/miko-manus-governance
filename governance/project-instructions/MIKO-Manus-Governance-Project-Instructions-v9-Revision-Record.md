# Project Instructions v8 → v9 修訂紀錄

- 文件名稱：MIKO Manus Governance｜Project Instructions v9
- 文件用途：保存 v8 原稿、候選 v9 修訂、差異、測試與回復證據
- 文件狀態：CANDIDATE；未正式採用、未修改 Project Settings、未宣稱 Runtime 生效
- 來源與版本：遠端候選分支 `manus/governance-acceptance-hardening-v0.1.1`；重讀 HEAD `21bdb9858fff41b1ae9b982925ae901dcd6c946d`
- 本次實際完成範圍：v8 原稿封存、建立 v9 文件、逐條差異與規則衝突檢查、正反例／異常／回復測試、SHA-256 manifest
- 未完成／未知／阻塞項目：獨立稽核 `NOT_RUN`；Project Settings v9 `NOT_SAVED`；Runtime `NOT_VERIFIED`；正式採用 `NOT_ADOPTED`
- 驗證狀態：本機 `SELF_ACCEPTED`／`PASS_WITH_GAPS`；遠端 Push 與讀回待本次 Commit 後執行
- 後續動作：Commit → Push 同一候選分支 → 遠端讀回 → SHA-256 比對；不 Merge、不 Release

## 一、取代鏈與原稿保護

`v7 → v8 candidate (a51a457 → 21bdb98) → v9 candidate (本次)`。

v8 原稿未覆寫，保存於：
`archive/project-instructions-v8-original/MIKO-Manus-Governance-Project-Instructions-v8.md`

v8 原稿、工作副本與封存副本 SHA-256：
`787d5e1262c27c0fc5fc202fdab8d01d526eabc340d777b2e401ac72851b5b41`

## 二、逐條修改與理由

| ID | v9 新增／變更 | 修改理由 | 保留與衝突判定 |
|---|---|---|---|
| V9-01 | 版本標頭改為 v9，明確標示由 v8 累積修訂且不取代 v8 原稿 | 建立可追溯版本與取代鏈 | 保留 v8 原文；不覆寫 |
| V9-02 | §11.1 原稿、版本與取代鏈 | 納入原稿封存、完整 diff、理由、驗證、失敗與回復要求 | 與 §5 累積式演進一致，屬補強 |
| V9-03 | §11.2 證據與主張標籤及流程鎖計數 | 防止推論、未查證與 UNKNOWN 升格為事實或 PASS | 與既有狀態定義相容；增加可查核標籤 |
| V9-04 | §11.3 官方來源與第一手證據 | 高風險／動態資訊需可追溯原始證據 | 與 §6、§8.2 來源核對要求一致 |
| V9-05 | §11.4 授權、平台核准、工具能力分離 | 防止授權、平台核准與實際能力互相替代 | 與 §1.4、§8 權限分離一致 |
| V9-06 | §11.5 寫入前後驗證及 `_to_delete/` 刪除保護 | 防止未保存原稿、未讀回、永久刪除及繞過拒絕 | 與 §5 累積保存及固定硬禁止一致 |
| V9-07 | §11.6 唯一 Writer 與不相依工作繼續 | 保持既有 Task／Writer，避免單一阻塞擴大 | 與 §3.3、§9.1 唯一 Writer 一致 |
| V9-08 | §11.7 完整驗收條件 | 明確區分功能、整合、E2E、異常、回復、讀回與獨立證據 | 與 §6 PASS 定義及 §4 稽核分離一致 |
| V9-09 | §11.8 交付狀態分離 | 防止 Saved、Delivered、Accepted、Implemented、Tested、Released、Installed、Loaded、Runtime、Pinned Readback 互相推定 | 依使用者提供的十個狀態逐項保留 |
| V9-10 | §11.9 v9 執行與版本保護程序 | 將本次執行順序固化為可驗收流程 | 與 §6 流程鎖及 §9.1 證據契約一致 |
| V9-11 | §11.10 明確禁止與 CANDIDATE 保持 | 防止推 main、Merge、Release、Project Settings、正式採用與 Runtime 升格 | 與 §1.2、§5、§8.2、§10 一致 |

## 三、衝突與取代檢查

- `FEATURE_SAVE_GATE`：保留；v9 不削弱功能級立即存檔與讀回閘門。
- `SELF_ACCEPTED` 與 `INDEPENDENT_AUDIT_NOT_RUN`：均保留且分離。
- `STOPPED_BY_USER`、`PAUSED_BY_USER`、敏感值硬禁止：保留。
- `main`／Merge／Release／Runtime：v9 仍明確限制，不新增放行權。
- 六層標題與十個列舉狀態的數量不一致：此為使用者輸入中的原始表述，v9 保留列舉的十個狀態；需 MIKO 後續決定是否將標題改為「十層交付狀態」。目前標記 `CONFLICT`／`UNKNOWN`，不升格 PASS。

## 四、失敗與回復

1. `v9-prepare`：封存複製命令因暫存備份未包含 archive 目錄而 Exit Code 1；根因為備份範圍只複製了 `governance/`，未包含 archive。修正為從備份的 v8 文件重新建立 archive，重跑成功。
2. `v9-tests`：負向測試器將規則要求保留的片語「不得直接推 main」誤判為禁止內容；Exit Code 1。文件未修改，改以檢查升格語句「已直接推 main」後重跑成功。
3. `v9-tests-repair`：衝突測試器要求不存在的精確片語「不得 Merge」；實際 v9 使用「不得推送 `main`、Merge、發布 Release」。Exit Code 1。讀回 stdout 後修正等價檢查，重跑成功。
4. `git diff --no-index` Exit Code 1：表示兩個文件確實有差異，差異檔已保存；非驗收失敗。

回復方式：以封存 v8 文件及 SHA-256 `787d5e...b5b41` 還原；不得刪除 v9 失敗證據。

## 五、測試索引

| Test ID | 目的 | 實際狀態 | 證據 |
|---|---|---|---|
| V9-STRUCT-001 | v8、v9、archive 存在；archive 與 v8 一致；v9 狀態與 §11 完整 | PASS | `evidence/governance-v9/01-structure-test.stdout` |
| V9-NEG-001 | 防止 ADOPTED、Runtime VERIFIED、已推 main、已完成 Release 升格 | PASS | `evidence/governance-v9/02-negative-edge-test.stdout` |
| V9-CONFLICT-001 | 確認既有核心邊界與 FEATURE_SAVE_GATE 保留 | PASS | `evidence/governance-v9/03-conflict-check.stdout` |
| V9-ROLLBACK-001 | 封存 v8 可回復且 SHA-256 一致 | PASS | `evidence/governance-v9/04-rollback-test.stdout` |
| V9-DIFF-001 | 保存完整 v8→v9 diff | PASS_WITH_GAPS | `evidence/governance-v9/v8-to-v9.diff`；diff 命令 Exit Code 1 為有差異 |
| V9-REMOTE-001 | Push 後遠端讀回與 SHA-256 | NOT_RUN | 待 Commit／Push |
| V9-INDEP-001 | 獨立稽核 | NOT_RUN | 尚無獨立驗收者 |
| V9-RUNTIME-001 | Project Settings／Runtime | NOT_RUN | 本次明確禁止修改／啟用 |

## 六、完整任務狀態表

| 項目 | 狀態 | 證據／原因 |
|---|---|---|
| 讀取遠端候選現況 | PASS | `21bdb9858fff41b1ae9b982925ae901dcd6c946d` |
| 保存 v8 原稿 | PASS | archive + SHA-256 |
| 建立 v9 修訂稿 | PASS | v9 文件存在，§11.1–§11.10 存在 |
| 逐條差異與理由 | PASS | 本文件與 diff |
| 規則衝突檢查 | PASS_WITH_GAPS | 使用者「六層」標題與十狀態列舉待決 |
| 正例測試 | PASS | V9-STRUCT-001 |
| 反例／邊界測試 | PASS | V9-NEG-001 |
| 異常與回復測試 | PASS | V9-ROLLBACK-001；保留兩次測試器 FAIL |
| Commit | NOT_RUN | 待正式保存本紀錄後執行 |
| Push | NOT_RUN | 待 Commit 後執行 |
| 遠端讀回 | NOT_RUN | 待 Push 後執行 |
| 獨立稽核 | NOT_RUN | 未安排獨立驗收者 |
| 正式採用 | NOT_ADOPTED | 本次禁止升格 |
| Project Settings | NOT_SAVED | 本次禁止修改 |
| Runtime | NOT_VERIFIED | 本次禁止啟用 |
