# v9 → 修正版候選逐條 Revision Record

- Source: `governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v9.md`
- Target: `governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v9-repaired-candidate-20261205.md`
- Mapping rows: `574`
- 完整欄位與每行原文／修訂文見 `revision-record.jsonl`；不得以本摘要取代 JSONL。

| Change ID | Original line/text | Revised line/text | Type | Reason | Test ID | Result |
|---|---|---|---|---|---|---|
| v9-0001 | MIKO Manus Governance｜Project Instructions v9 | MIKO Manus Governance｜Project Instructions v9 修正版候選 2026-12-05 | MODIFY | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0002 | 文件狀態：CANDIDATE｜由 v8 累積修訂，不取代 v8 原稿 | 文件狀態：CANDIDATE｜v9 的新修正版候選，不覆寫 v8 或 v9 原稿 | MODIFY | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0003 |  | 修正版識別：v9-repaired-candidate-20261205 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0520 | ### 11.8 六層交付狀態分離 | ### 11.8 交付狀態鏈（十個狀態） | MODIFY | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0522 | 以下狀態必須分開記錄，不得合併或互相推定：保存（Saved）、送達（Delivered）、接手（Accepted）、施工（Implemented）、測試（Tested）、發布（Released）、安裝（Installed）、載入（Loaded）、Runtime（Runtime Verified）、固定版本讀回（Pinned Version Readback）。任何一層沒有證據，都不得推定下一層成立。 | 以下十個狀態必須分開記錄，不得合併或互相推定：`SAVED`（已保存）、`DELIVERED`（已送達）、`ACCEPTED`（已接手／接受）、`IMPLEMENTED`（已施工）、`TESTED`（已測試）、`RELEASED`（已發布）、`INSTALLED`（已安裝）、`LOADED`（已載入）、`RUNTIME_VERIFIED`（Runtime 已驗證）、`PINNED_VERSION_READBACK`（固定版本已讀回）。每一狀態均須記錄：狀態意義、進入條件、必要證據、退出條件、失敗狀態、前置依賴及是否允許跳過。未有證據時標示 `NOT_APPLICABLE`、`NOT_RUN`、`UNKNOWN` 或 `BLOCKED` 中適用者，不得當成 `PASS`。SAVED 不等於 DELIVERED；DELIVERED 不等於 ACCEPTED；ACCEPTED 不等於 IMPLEMENTED；IMPLEMENTED 不等於 TESTED；TESTED 不等於 RELEASED；RELEASED 不等於 INSTALLED；INSTALLED 不等於 LOADED；LOADED 不等於 RUNTIME_VERIFIED；RUNTIME_VERIFIED 不等於 PINNED_VERSION_READBACK。除非前一狀態明確不適用且記錄理由，不得跳過；本候選不因文件存在而宣稱任何平台或 Runtime 狀態。 | MODIFY | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0531 |  |  | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0532 |  | ### 11.11 本修正版證據補正與版本識別 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0533 |  | 本文件是新建立的 `v9-repaired-candidate-20261205`，不取代 `MIKO-Manus-Governance-Project-Instructions-v8.md`、`MIKO-Manus-Governance-Project-Instructions-v9.md` 或 archive。完整 v9→本修正版 diff、逐條 mapping、缺口、測試與回復證據均位於 `evidence/governance-v9-repair-20261205/`；每個證據檔須以實際命令、時間、Exit Code、stdout、stderr、Expected、Actual 及 hash 讀回核對。 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0534 |  |  | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0535 |  | ### 11.12 UNIQUE Writer 與寫入範圍 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0536 |  | 本輪唯一 Writer：`Manus session GbBkTOKECwIjAZ25FXnZEU`，執行環境為 macOS 使用者桌面 `device:61a1df5b-278a-40ad-8454-eb5808dc0ee2`，工作副本為 `/tmp/miko-manus-governance-v9`。唯一寫入範圍限既有候選分支 `manus/governance-acceptance-hardening-v0.1.1` 的新修正版候選、`evidence/governance-v9-repair-20261205/`、修訂紀錄、manifest、凍結紀錄及測試器；v8、v9、archive 與既有歷史證據為唯讀保護範圍。寫入前必須檢查 HEAD、工作樹及其他 Writer；寫入中若發現分支／檔案變更衝突，停止寫入並保存現況；寫入後必須檔案讀回、Git 讀回及 SHA-256 比對。Writer 中斷時只能在重新核對 HEAD、工作樹、範圍及授權後恢復，不得新增第二 Writer 或換帳號、工具、路徑繞過衝突。 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0537 |  |  | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0538 |  | ### 11.13 官方／第一手來源登錄 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0539 |  | 本輪直接使用的高風險或動態來源必須在 `source-register.md` 登錄：來源名稱、官方 URL 或工具識別、發布日期、生效日期、查閱日期、適用版本與支持主張。未知日期明列 `UNKNOWN`。使用者提供的 HEAD、版本及要求標示 `USER_PROVIDED`，實際 Git／檔案／hash／測試輸出標示 `VERIFIED`，推導或未直接查證主張不得標示 `VERIFIED`。 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0540 |  |  | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0541 |  | ### 11.14 流程鎖適用範圍與主張計數 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0542 |  | 流程鎖只要求正式交付主文件最後一行使用固定格式；原始 stdout、stderr、manifest、diff、JSONL 與機器資料保持原格式，由正式主文件引用並統計。每個可查核主張恰有一個標籤：`VERIFIED` 計入通過；`USER_PROVIDED`、`REPORTED`、`INFERRED`、`ASSUMED`、`NOT_VERIFIED`、`CONFLICT`、`INSUFFICIENT_DATA` 計入降級；`UNKNOWN` 計入 UNKNOWN。未標籤主張不得納入計數；NOT_READ、NOT_RUN、BLOCKED 不得升格 PASS。 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0543 |  |  | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0544 |  | ### 11.15 C1–C16 與 AC 分離 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0545 |  | C1–C16 不是 AC-01～AC-07 的別名。必須先記錄原始定義來源、版本、適用範圍及歷史證據；找不到定義時使用 `UNKNOWN_DEFINITION`，不得自行編造測試並宣稱原測試通過。歷史 C3 `NOT_RUN` 必須保留；本輪若另執行 C3，須以新的 Test ID、時間及證據保存，不能覆蓋歷史結果。C 結果不得代替 AC 結果，AC 結果也不得代替 C 結果。 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0546 |  |  | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0547 |  | ### 11.16 完整測試紀錄與回復鏈 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0548 |  | 每個 Test ID 必須在 `test-records.md` 記錄 Test Name、AC Mapping、Purpose、Preconditions、Environment、完整實際 Command、Asia/Taipei Started At／Ended At、Expected、Actual、Exit Code、原始 stdout、原始 stderr、Evidence Path、Result 及 Recovery。中途失敗必須保留測試前狀態、原始失敗命令與輸出、影響、回復命令、回復後狀態、檔案讀回、SHA-256 及回復後行為測試；macOS 不使用未驗證的 GNU-only 命令。 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0549 |  |  | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0550 |  | ### 11.17 自我驗收、凍結與獨立稽核分離 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0551 |  | `MIKO-Manus-Governance-Repair-Self-Check.md` 僅代表 Manus 自我驗收。送交獨立稽核前，固定候選 Commit、HEAD、必要檔案 hash、測試證據版本及候選凍結紀錄；凍結期間不得修改候選。獨立稽核者必須未參與本輪製作、修正、測試及自我驗收，直接讀取凍結版本及原始證據；任何 AC 為 UNKNOWN、FAIL 或 NOT_RUN 時，不得回報整體 `INDEPENDENT_AUDIT = PASS`。 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0552 |  |  | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0553 |  | ### 11.18 修正版交付狀態 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0554 |  | 本修正版本身仍為 `CANDIDATE`、正式採用 `NOT_ADOPTED`、Project Settings `NOT_SAVED`、Runtime `NOT_VERIFIED`、Merge `NOT_RUN`、Release `NOT_RUN`、main Push `NOT_RUN`。候選檔案保存、Commit、Push、遠端讀回、獨立稽核與 Runtime 狀態必須分開報告，不得互相推定。 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0555 |  |  | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0556 |  | 主張清冊（每列恰一個標籤）： | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0557 |  | \| Claim ID \| 主張 \| 標籤 \| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0558 |  | \|---\|---\|---\| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0559 |  | \| CL-01 \| v8、v9、archive 與修正版路徑分離 \| VERIFIED \| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0560 |  | \| CL-02 \| v8 與 archive SHA-256 一致 \| VERIFIED \| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0561 |  | \| CL-03 \| 修正版未覆寫 v8/v9 \| VERIFIED \| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0562 |  | \| CL-04 \| 十個交付狀態逐一保留 \| VERIFIED \| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0563 |  | \| CL-05 \| 流程鎖只要求正式主文件最後一行 \| VERIFIED \| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0564 |  | \| CL-06 \| Writer 身分與範圍已明確定義 \| VERIFIED \| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0565 |  | \| CL-07 \| C1–C16 與 AC 分離 \| VERIFIED \| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0566 |  | \| CL-08 \| 歷史 C3 保留 NOT_RUN \| VERIFIED \| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0567 |  | \| CL-09 \| 本候選仍為 CANDIDATE \| VERIFIED \| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0568 |  | \| CL-10 \| Project Settings 已保存 \| NOT_VERIFIED \| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0569 |  | \| CL-11 \| Runtime 已生效 \| NOT_VERIFIED \| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0570 |  | \| CL-12 \| 使用者提供的基線 HEAD 與實際遠端 HEAD 一致 \| USER_PROVIDED \| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0571 |  | \| CL-13 \| 官方來源發布／生效日期均已取得 \| UNKNOWN \| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0572 |  | \| CL-14 \| C1–C16 原始定義均可讀 \| UNKNOWN \| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0573 |  | \| CL-15 \| 獨立稽核已通過 \| UNKNOWN \| | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
| v9-0574 |  | 流程鎖：通過 9 項／降級 3 項／UNKNOWN 3 項 | ADD | 補正前次獨立稽核指出的直接證據缺口或規則矛盾 | MAP-LINE-001 | PASS |
