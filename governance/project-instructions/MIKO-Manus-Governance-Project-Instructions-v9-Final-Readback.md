# Project Instructions v9 最終遠端讀回紀錄

- 文件狀態：CANDIDATE；未正式採用
- 目標 Repository：`icashkin-cmyk/miko-manus-governance`
- 目標分支：`manus/governance-acceptance-hardening-v0.1.1`
- Push 前基線：`21bdb9858fff41b1ae9b982925ae901dcd6c946d`
- v9 內容 Commit：`b247ff0635b08b37f03fb48c64072e749bc69be8`
- 第一次 Push：Exit Code 0；遠端讀回 HEAD 等於 `b247ff0635b08b37f03fb48c64072e749bc69be8`
- v9 本機 SHA-256：`3922737be7dfe23e73ed3d1ce0cb97a777cab652da868ef590b212faa1c12a29`
- v9 遠端讀回 SHA-256：`3922737be7dfe23e73ed3d1ce0cb97a777cab652da868ef590b212faa1c12a29`
- v8 本機 SHA-256：`787d5e1262c27c0fc5fc202fdab8d01d526eabc340d777b2e401ac72851b5b41`
- v8 遠端讀回 SHA-256：`787d5e1262c27c0fc5fc202fdab8d01d526eabc340d777b2e401ac72851b5b41`
- 遠端讀回：`PASS`

## 分開狀態

| 層級 | 狀態 | 證據 |
|---|---|---|
| Saved | PASS | 本機 v8 archive、v9 文件與 evidence |
| Delivered | PASS | Push Exit Code 0，遠端 HEAD 等於內容 Commit |
| Accepted | NOT_RUN | 無 MIKO 正式 APPROVE 證據 |
| Implemented | PASS_WITH_GAPS | 候選文件已建立；不代表 Runtime |
| Tested | PASS_WITH_GAPS | 正反例、衝突、回復測試 PASS；獨立稽核 NOT_RUN |
| Released | NOT_RUN | 本次禁止 Release |
| Installed | NOT_RUN | 未安裝 |
| Loaded | NOT_RUN | 未載入 Project Settings |
| Runtime Verified | NOT_VERIFIED | 本次禁止啟用 |
| Pinned Version Readback | PASS | 遠端分支 HEAD 與 v8/v9 SHA-256 已讀回一致 |

## 未解決問題

1. 使用者要求的「六層」標題實際列出十個交付狀態，保留原始表述並標示 `CONFLICT`／`UNKNOWN`，待 MIKO 決定是否改名。
2. 獨立稽核仍為 `NOT_RUN`。
3. Project Settings v9 仍為 `NOT_SAVED`；本次明確未修改。
4. 正式採用仍為 `NOT_ADOPTED`。

流程鎖：通過 7 項／降級 2 項／UNKNOWN 1 項
