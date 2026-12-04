# Manus 執行紀錄｜FEATURE_SAVE_GATE v8 GitHub 候選寫入

## 1. 任務識別

- 專案：MIKO Manus Governance
- Task ID／Feature ID：`FEATURE_SAVE_GATE-V8-GITHUB-WRITE-20261204`
- 日期與時區：2026-12-04（Asia/Taipei）
- 工作分支／工作副本：`manus/governance-acceptance-hardening-v0.1.1`／GitHub temporary clone
- 執行前 Commit：`1693fde2abf4872bb9fc5c3b799e24470058e74e`
- 執行後 Commit：由本紀錄建立後填入 Git commit 實際值；Push 後以遠端讀回為準
- 範圍：Project Instructions v8 候選、manus-core 功能級保存條款、規則候選文件、執行證據
- 未涉及：平台 Project Settings 寫入、正式採用、Merge、Release、Runtime 啟用、VERSION 正式版號變更

## 2. 執行前狀態

- 原始問題：工作區沒有正式核心／VERSION／Git remote；先前缺口標示 `NOT_READ`、`NOT_RUN`、`UNKNOWN`。
- GitHub 讀回：Repository `icashkin-cmyk/miko-manus-governance` 可讀；候選分支存在；基線 HEAD 為 `1693fde2…`。
- 原始測試結果：本次寫入前無 v8 GitHub 候選提交，記為 `NOT_RUN`。
- 已知缺口：獨立稽核尚未完成；Runtime 尚未驗證；平台仍保存 v7。
- 尚未確認：Push 後遠端 HEAD、CI 結果與獨立稽核結果。

## 3. 執行流程

1. 執行 GitHub auth／Repository／候選分支讀回：連線成功，分支存在。
2. Clone 並切換遠端候選分支：成功，基線 `1693fde2…`。
3. 建立 Project Instructions v8：加入 `FEATURE_SAVE_GATE`，保留 v7 全文及正式權限邊界。
4. 修改 `skills/manus-core/SKILL.md`：只新增 §2.10a，不刪除既有條款。
5. 新增規則候選與本執行紀錄。
6. 執行格式、條款、diff、測試與 hash 驗證。
7. 建立候選 Commit 並 Push 至候選分支。
8. Fetch／遠端 HEAD／檔案讀回驗證。

## 4. 測試與實測證據

| 測試 ID | 目的 | 命令／方法 | 預期 | 實際 | Exit Code | 狀態 | 證據 |
|---|---|---|---|---|---:|---|---|
| V8-REMOTE-READ | 讀回 Repository 與分支 | GitHub connector `repo view`、branch API | Repository／分支存在 | 已讀回 | 0 | PASS | terminal output |
| V8-FORMAT | v8 檔案與核心格式 | `python3`／`grep` | 必要條款存在 | 待執行 | UNKNOWN | NOT_RUN | 本檔 |
| V8-DIFF | 核對只新增條款 | `git diff --check`、diff inspection | 無空白錯誤、無刪除既有核心段落 | 待執行 | UNKNOWN | NOT_RUN | 本檔 |
| V8-SKILL | 核心 Skill 驗證 | `quick_validate.py` | PASS | 待執行 | UNKNOWN | NOT_RUN | 本檔 |
| V8-HASH | 保存後 hash | `shasum -a 256` | hash 可重現 | 待執行 | UNKNOWN | NOT_RUN | manifest |
| V8-PUSH | 候選分支 Push | `git push origin candidate-branch` | Exit Code 0 | 待執行 | UNKNOWN | NOT_RUN | 本檔 |
| V8-REMOTE-READBACK | Push 後遠端讀回 | `git ls-remote`／`git fetch`／檔案讀回 | HEAD 與檔案一致 | 待執行 | UNKNOWN | NOT_RUN | 本檔 |
| V8-INDEPENDENT | 獨立稽核 | 獨立驗收者重跑 | 完成稽核 | 尚無獨立驗收者 | NONE | NOT_RUN | 本檔 |
| V8-RUNTIME | Runtime／冷啟動 | 平台設定讀回與新對話測試 | v8 實際載入 | 尚未執行 | NONE | NOT_RUN | 本檔 |

## 5. 修改與保存紀錄

- 新增：`governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v8.md`
- 新增：`governance/proposals/FEATURE_SAVE_GATE-v8.md`
- 修改：`skills/manus-core/SKILL.md`
- 新增：本執行紀錄與 hash manifest
- Commit ID：待實際建立後填入
- SHA-256：待保存後計算
- GitHub Push：待實際執行
- Merge／Release／Deploy：`NOT_RUN`
- Runtime 啟用：`NOT_RUN`

## 6. 失敗與未完成項目

- `NOT_READ`：工作區正式核心與 VERSION 不存在；已改由 GitHub 候選分支讀回，但尚未完成正式跨來源採用核對。
- `INDEPENDENT_AUDIT_NOT_RUN`：尚無獨立驗收者重跑治理核心變更。
- `NOT_RUN`：平台 Project Settings v8 寫入、冷啟動、Runtime 行為測試。
- `UNKNOWN`：Push 前 CI、獨立稽核、Runtime 生效。
- 正式採用：`NOT_ADOPTED`。

## 7. 最終驗收判定

- 功能測試：`UNKNOWN`
- 專項測試：`UNKNOWN`
- 完整回歸：`NOT_RUN`
- 保存驗證：`NOT_RUN`
- 整合測試：`NOT_RUN`
- E2E：`NOT_RUN`
- 獨立稽核：`NOT_RUN`
- 部署狀態：`NOT_RUN`
- Runtime 狀態：`NOT_RUN`

## 8. 下一步建議

1. 先完成候選 Commit、Push 與遠端讀回。
2. 由獨立驗收者重跑 v8 核心／治理變更與反例測試。
3. 經 MIKO 正式決策後，才將完整 v8 寫入平台 Project Settings。
4. 平台寫入後重新 `config load`、執行冷啟動與硬閘門行為測試。
5. 不涉及本次授權的 Merge、Release、Runtime 啟用仍不得執行。

## 9. 提供審查的完整資料

- 基線 Commit：`1693fde2abf4872bb9fc5c3b799e24470058e74e`
- 變更檔案：本紀錄第 5 節
- 測試命令、stdout／stderr：由本任務 terminal evidence 保存；若未執行標 `NOT_RUN`，不以摘要代替。
- 前後 Diff：`git diff 1693fde2abf4872bb9fc5c3b799e24470058e74e`。
- 錯誤與 Traceback：NONE（若後續發生則追加，不刪除原始失敗）。
- 尚未解決：獨立稽核、平台 v8 寫入、Runtime 冷啟動。
