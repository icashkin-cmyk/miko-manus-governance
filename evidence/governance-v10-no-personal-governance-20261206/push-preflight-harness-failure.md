# Push Preflight Harness Failure｜2026-12-06

- 現象：初版 staging 斷言將「不覆寫既有 K01/K52」錯誤實作成檢查既有 root K01 內容不可與 v10 K01 相似，造成 AssertionError。
- 分類：測試器斷言錯誤，不是 v10 文件、知識卡或歷史檔案內容失敗。
- 影響：Push 前 staging 命令 Exit Code 1；未執行 Commit 或 Push。
- 修正：改為確認既有 root `knowledge-cards/K01.md`、既有 proposal K52 仍存在且 Git clone 工作樹未修改；v10 僅寫入 `knowledge-cards/v10-candidate/`。
- 回復：保留已建立的未提交候選檔，修正命令後重跑。

## 第二次斷言錯誤

- 現象：修正版又假設既有 K52 位於 `knowledge-cards/proposals/kcards/K52.md`，但該路徑在目標 clone 中不存在。
- 分類：遠端路徑盤點不足造成的測試器路徑錯誤。
- 處理：停止 staging 驗收，先讀回 `find knowledge-cards -iname '*K52*'` 的實際結果，再更新斷言。
- 狀態：未 Commit、未 Push。
