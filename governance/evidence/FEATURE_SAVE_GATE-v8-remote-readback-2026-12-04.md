# FEATURE_SAVE_GATE v8｜GitHub 遠端讀回與修正紀錄

- Repository：`icashkin-cmyk/miko-manus-governance`
- 分支：`manus/governance-acceptance-hardening-v0.1.1`
- 基線：`1693fde2abf4872bb9fc5c3b799e24470058e74e`
- 第一次候選 Push：`a51a45701b89b7ec389c81751461f14232eeccda`

## 原始失敗（保留）

第一次 Push Exit Code 為 0，遠端分支 HEAD 已讀回 `a51a457…`；但遠端讀回驗證要求的 `governance/evidence/FEATURE_SAVE_GATE-v8-sha256.txt` 未被包含在第一次 Commit，因此該項為 `FAIL`。原因是寫入腳本在 Commit 前未執行 manifest 建立步驟。未刪除或掩蓋此失敗。

## 修正

新增 SHA-256 manifest 與本報告；不更改 Project Instructions v8 的規則內容，不修改 VERSION，不 Merge、不 Release、不啟用 Runtime。

## 驗收條件

- 候選分支 HEAD 可讀回。
- Project Instructions v8 存在且包含 `FEATURE_SAVE_GATE`。
- `skills/manus-core/SKILL.md` 存在 §2.10a。
- Manifest 內每個 hash 與遠端讀回檔案內容一致。
- Push Exit Code 為 0。

## 狀態

- 第一次 Push：`PASS`
- 第一次完整遠端 manifest 讀回：`FAIL`（已保留原始原因）
- 修正後 Push：待本 Commit 完成並由遠端讀回驗證
- 正式採用：`NOT_ADOPTED`
- Runtime：`NOT_VERIFIED`
- 獨立稽核：`NOT_RUN`
