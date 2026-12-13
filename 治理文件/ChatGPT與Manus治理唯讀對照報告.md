# ChatGPT V10 候選 × Manus 治理唯讀對照報告

文件狀態：`READONLY_REVIEW`／`NOT_ADOPTED`／`NOT_RUNTIME_VERIFIED`

本報告只做來源讀取、條款對照與候選修訂建議。未修改 ChatGPT 自訂指令、ChatGPT 專案指令、Manus Project Instructions、miko-core、manus-core、Project Settings、Runtime、正式 Skill、GitHub 遠端或工作區正本；未 Push、Merge、Release。

## 1. 結論

**目前不可直接同步。判定：`ACCEPT_WITH_CHANGES`（候選對照可接受；正式同步 `BLOCKED`）。**

可以保留並納入候選設計的內容：Manus 第一意見與主動交付、證據分層、狀態誠實、Recommendation／Optimization／Solution、反向檢查、逐項回應、修正後再次交付、流程鎖，以及使用者保留最終決策權。

不能直接採用的內容：

1. 把 ChatGPT 定義成所有任務「永遠」必用的獨立第二意見。正式 miko-core 目前規則是其他 AI 依 MIKO 指定或適用 Gate 使用；ChatGPT 回覆本身也不能取代 `independent-audit`。
2. 把兩份 ChatGPT 候選稿直接寫進 miko-core 或 Project Instructions，因為它們仍是候選稿，且會與既有唯一 Task／唯一 Writer／狀態來源及 FEATURE_SAVE_GATE 重疊。
3. 把本機 V10 候選包或舊路徑視為遠端現行 V10。遠端治理分支目前找不到先前記錄的 `governance/project-instructions/MIKO-Manus-Governance-Project-Instructions-v10-no-personal-governance-candidate-20261206.md` 路徑。
4. 把 K01／K04／K07／K51／K52／K54 的候選映射當成正式載入。映射檔自身標示 `CANDIDATE／PROPOSED／NOT_ADOPTED`，且 K54 尚未進入遠端正式 knowledge-cards 路徑。

最小可行方向：將 ChatGPT 協同流程作為「可由 MIKO 指定啟用的第二意見 SOP 候選」，將跨任務通用的證據與狀態規則交由現行核心／V10 的既有規則承接；不建立第二套 Task、Writer、Owner、狀態機、證據帳本或 FEATURE_SAVE_GATE。

## 2. Source Identity Matrix

| Source ID | 來源 | 實際身分／版本 | 狀態 | SHA-256／HEAD | 本輪用途 |
|---|---|---|---|---|---|
| S01 | `/Users/a2/Downloads/ChatGPT全域自訂指令_完整合併稿 2.txt` | `MIKO｜ChatGPT／Codex自訂指令｜V3.6-CANDIDATE｜2026-09-29`；141 行、20,618 bytes | 候選；非 V10 文件 | `73d7fbc4ab809b4d7045640746dd88c7fce2a5f5c1982a13ee51343486548b5d` | 跨聊天室角色、證據、狀態、唯一 Active Task、領域隔離 |
| S02 | `/Users/a2/Downloads/manus 協同 gpt 交接事宜.md` | 流程格式鎖；636 行、22,945 bytes | 使用者提供候選；文件內明示不代表已安裝／載入／採用 | `4146a2941b613a6aaeb2119c0152d0cc466974541bfe4e4cdba64c87ed03d294` | Manus／ChatGPT 協同閉環、三大面向、逐項回應 |
| S03 | 本機 V10 候選包 `.../MIKO-Manus-Governance-Project-Instructions-v10-no-personal-governance-20261206-candidate.md` | V10 無特定個人治理候選；621 行、35,259 bytes | `CANDIDATE`／`NOT_ADOPTED`；非正式設定讀回 | `932c2c5d5670cfce5fc3ba4deb0e13ae51671b6c6124d9b52f8a867862757bdf` | Manus 現行候選 Project Instructions 基準 |
| S04 | `https://github.com/icashkin-cmyk/miko.git` | `main`；HEAD `42df3774cb765bb891e1f156700aaa24b2491cc2`；VERSION `1.2.72`；`miko-core v1.73` | 正式 Repository HEAD 可讀；本輪唯讀 | `skills/miko-core/SKILL.md` SHA `5e3056e9ea4cdfa32668c2df95541719dc3fff6e402f9331d6081b8744ee8104` | 正式核心、唯一狀態來源、第二意見及獨立稽核邊界 |
| S05 | `https://github.com/icashkin-cmyk/miko-manus-governance.git` | 分支 `manus/governance-acceptance-hardening-v0.1.1`；遠端 HEAD `d9469ed072f9d3f963a02866f9481e491c91caef` | 候選治理分支 | 目前遠端 `skills/manus-core/SKILL.md` 存在；先前 V10 Project Instructions 路徑在此分支 `NOT_FOUND` | 遠端候選路徑、K01／K02–K51 proposal inventory |
| S06 | `.../outputs/karpathy.../K54-regulatory...-candidate-r1.md` | `K54` `v10-candidate-r1` | `PROPOSED`／`NOT_ADOPTED`／`NOT_VERIFIED` | `21db1d99dacca682fa9334c1d7324de2294c3062fccce5556494f39dc546eb86` | K54 跨卡路由與輸出契約候選 |
| S07 | `/Users/a2/.manus/skills/performance-optimization/SKILL.md` | `performance-optimization`；267 行、16,904 bytes | 可讀 Skill；本次非效能主題 | `4faf8222e2f1adf55458501bb3ab16fee81b229041421a8b733feb545af26853` | 確認 K53 維持效能專責 |

### Source Identity Findings

- `S01` 明確是 `V3.6-CANDIDATE`，不能以檔案被要求「同步到 V10」推論檔案自身已升版為 V10。
- `S02` 是 636 行協同候選稿，內容明確說明文件存在不代表安裝、載入或採用。
- 遠端治理分支實際列出 `skills/manus-core/SKILL.md`、`knowledge-cards/K01.md` 與 `knowledge-cards/proposals/kcards/K02.md`～`K51.md`；沒有讀到先前指定的 V10 Project Instructions 路徑。這是 `NOT_FOUND`，不代表 Repository 全部沒有 V10。
- 本機 V10 候選包與遠端候選分支不是同一個可直接互認的來源；不能以本機檔案取代遠端讀回。

## 3. 條款對照表

| 主題 | ChatGPT 候選內容 | Manus／核心已有內容 | 判定與處理 |
|---|---|---|---|
| 第一意見與原始執行者 | S02 §一 1，Manus 負責分析、規劃、執行、測試、交付 | V10 §§1.1–1.2；miko-core 閉環與執行路由 | `PASS_WITH_GAPS`；可保留，不另造角色系統 |
| 主動交付 | S02 §§三、九、十 A；不得等使用者追問 | V10 自主執行、交付與正式回報；miko-core 收工與可保存輸出 | `PASS_WITH_GAPS`；可整合為交付要求，保留既有四態 |
| ChatGPT 第二意見 | S02 §一 2：ChatGPT「永遠」是獨立第二意見 | miko-core：其他 AI 依 MIKO 指定；顧問團／四視角不等於獨立驗證；高風險依適用條件用 `independent-audit` | `CONFLICT-P1`；改成「MIKO 指定或適用 Gate 時啟用」 |
| ChatGPT 權限 | S02 §一 2 明確不取得施工、修改、發布、放行權 | V10 權限分離；MIKO 保留 APPROVE、正式採用與 Runtime | `PASS`；不得刪除或弱化 |
| 使用者最終決策 | S02 §一 3；MIKO 保留目標、權限、重大修改、外部操作與採納權 | V10 §§1.2、8；miko-core 正式放行與硬邊界 | `PASS`；保留為高位階限制 |
| 聊天室／領域隔離 | S02 §二；無法讀取歷史要 `NOT_READ`，不得猜狀態 | S01 §§6、記憶邊界；miko-core 狀態來源與 Scope 隔離 | `PASS_WITH_GAPS`；以現行來源優先順序承接，不以聊天室名稱單獨證明領域 |
| 唯一 Task | S01 §2、§7，唯一 Active Task／不另建第二 CURRENT_TASK | miko-core 交接、Skill 串接三問；K54 §核心責任明定不建立第二 Task | `PASS_WITH_GAPS`；必須指定現有 Task 契約，不新增平行狀態機 |
| 唯一 Writer | S01 §2、§5；S02 不授 ChatGPT Writer 權 | V10 唯一 Writer／Writer 依分層；K54 §四與§八 | `PASS_WITH_GAPS`；需補 CURRENT_WRITER_ID、寫入範圍與讀回責任，但不改正式 Writer 規則 |
| 證據分層 | S01 §4；S02 §七 2，授權、平台、執行、結果、讀回、測試、獨立驗收、交付、使用者確認分離 | miko-core 有來源、執行、測試、讀回、Runtime、獨立驗收分離；V10 §8、§9 | `PASS`；可作輸出欄位補強 |
| 狀態詞 | S02 §§五、七：PASS／PARTIAL／FAIL／BLOCKED／UNKNOWN／NOT_READ／NOT_RUN／NOT_FOUND | miko-core 與 V10 有更完整狀態：PASS_WITH_GAPS、SELF_ACCEPTED、INDEPENDENT_AUDIT_NOT_RUN、CONFLICT、STOPPED、PAUSED、任務四態 | `PASS_WITH_GAPS`；需建立等價映射，不得新增互相競爭的狀態機 |
| FEATURE_SAVE_GATE | S02 有存檔、讀回與測試精神，但未取代既有功能級 Gate | V10 §§439–462 明確規定 `FEATURE_SAVE_GATE` | `PASS_WITH_GAPS`；只引用現行 Gate，不複製第二份 |
| Recommendation | S02 §四 A | miko-core 四視角／建設性協助；V10 建議與後設回報 | `PASS_WITH_GAPS`；納入第二意見輸出欄位 |
| Optimization | S02 §四 B | miko-core 方案比較與品質閘門；K53 只管效能 | `PASS_WITH_GAPS`；非效能優化不得路由到 K53 |
| Solution | S02 §四 C | miko-core 解決／失敗／回復；V10 FAIL→修正→重測 | `PASS`；保留失敗出口與回復條件 |
| 反向檢查 | S02 §八、§五 4 | miko-core 四視角、反例、No Silent Supersession；K54 §五 | `PASS`；可統一為同一個反向檢查區段 |
| 逐項回應 | S02 §六；同意／部分同意／不同意、理由、證據、替代方案 | miko-core 逐項驗收與交付；V10 差異與失敗證據 | `PASS_WITH_GAPS`；作為 ChatGPT 協同 SOP，不升格為核心固定角色 |
| 再次交付與第二輪複核 | S02 §§六、十 C、十二 | miko-core 修正後回流與獨立稽核條件 | `PASS_WITH_GAPS`；需標示第二輪是 ChatGPT 複核還是正式 `INDEPENDENT_AUDIT`，不可混稱 |
| 流程鎖 | S02 §十一；ChatGPT 流程鎖與 Manus 交付鎖分開 | miko-core 流程鎖定義及 K54 僅計本次正式報告 | `PASS_WITH_GAPS`；以正式核心流程鎖為唯一計數規則，協同稿只提供呈現格式 |
| 正式採用／載入／Runtime | S02 第 636 行明確分離 | V10 §10；miko-core 正本／載入／Runtime 分離 | `PASS`；不得弱化 |

## 4. 衝突與缺漏清單

### P0

- **P0-01：角色固定化可能改變正式路由。**「ChatGPT 永遠是獨立第二意見」會把可選／指定的第二意見變成所有任務硬依賴，可能阻擋不相依工作、增加成本，並與 miko-core 的獨立稽核定義衝突。解除：改為 `CHATGPT_REVIEW=MIKO_SPECIFIED_OR_GATE_REQUIRED`；ChatGPT 複核不得自稱 `INDEPENDENT_AUDIT`。
- **P0-02：來源身分不一致。**本機 V10 候選、遠端治理候選分支及正式 miko Repository 的核心路徑／版本不同；未完成來源裁決前不能同步。

### P1

- **P1-01：V10 遠端路徑 `NOT_FOUND`。**先前記錄的 V10 Project Instructions 路徑在目前遠端分支不存在；必須重新指定現行目標路徑或確認它只是本機候選包。
- **P1-02：S01 版本是 V3.6，不是 V10。**需建立版本取代鏈：S01 V3.6 → ChatGPT V10 candidate，而不是直接宣稱同步。
- **P1-03：第二意見與獨立稽核未分層。**S02 的 ChatGPT 複核可作第二意見，但正式 `INDEPENDENT_AUDIT` 必須由符合獨立性條件的驗收者或流程執行。
- **P1-04：K 卡責任映射有候選依據，沒有正式載入證據。**K01／K04／K07／K51／K52／K54 映射來自候選 mapping；K53 以獨立效能 Skill 可確認，但 K53 不承接本次治理主責。
- **P1-05：核心 SHA 需以本輪 HEAD 讀回為準。**本輪 `git show HEAD:skills/miko-core/SKILL.md` 得到 `5e3056e9…`，與舊報告的 `b46dfe…` 不一致；舊 SHA 應標為歷史／待重驗，不可沿用。

### P2

- **P2-01：S02 有兩種流程鎖。**若未限定計數範圍，可能與 miko-core／K54 的 Claim／Check count 混算。建議僅正式 execution report 計數，歷史文件數字標 `HISTORICAL`。
- **P2-02：主動交付內容很多，但與 V10 六層交付狀態不是一一映射。**補一張狀態對照表即可，不需新增狀態。
- **P2-03：聊天室名稱不是唯一領域證據。**應以目前 Task、Project Scope、來源與狀態來源為主；名稱只能作輔助訊號。

## 5. 尚未涵蓋／需補強的必要規則

1. `CURRENT_TASK_ID`、`CURRENT_WRITER_ID`、`CURRENT_OWNER`、`CURRENT_WORKSPACE`、`CURRENT_HEAD`、`CURRENT_VERSION` 的實際欄位與來源。
2. ChatGPT 第二意見的啟動條件、輸入邊界、輸出位置、是否阻擋主 Task、失敗出口與逾時處理。
3. ChatGPT 複核與 `INDEPENDENT_AUDIT` 的明確差異及標籤。
4. Recommendation／Optimization／Solution 各自的 Claim／Evidence／AC 映射。
5. 第二輪複核若發現新差異，必須回到「最小修正→原失敗測試→反例→受影響回歸」，而不是直接改候選。
6. 來源二若只有對話貼文，必須維持 `USER_PROVIDED／NOT_INDEPENDENT_FILE`；不能宣稱已有獨立檔案或來源 Hash。
7. K54 的 `Conflict_ID` 欄位與 K46 跨卡依賴稽核入口需正式定義後才能使用；目前僅有候選規格。
8. V10 遠端現行路徑與 `skills/manus-core`／正式 `skills/miko-core` 的分層關係需裁決。

## 6. 建議保留、修正、補充與不得變更

### 建議保留

- Manus 是第一意見與原始執行者，但不因此取得正式採用或 Runtime 權。
- MIKO 保留目標、範圍、重大修改、權限、外部操作及最終採納權。
- 主動交付必須包含實際成果、證據、測試、未完成、風險與下一步。
- Recommendation／Optimization／Solution 三面向。
- 反向檢查、逐項回應、修正後再次交付。
- PASS／PARTIAL／FAIL／BLOCKED／UNKNOWN／NOT_READ／NOT_RUN／NOT_FOUND 的證據誠實原則。
- 保存、交付、接手、施工、測試、發布、安裝、載入、Runtime、固定版本讀回分離。

### 建議修正

- 將「ChatGPT 永遠是獨立第二意見」改為：「ChatGPT 在 MIKO 指定或適用審查 Gate 要求時，提供獨立於 Manus 第一意見的第二意見；是否構成正式獨立稽核，依 `independent-audit` Gate 判定。」
- 將聊天室名稱判斷改為「聊天室名稱可作領域提示；實際路由以唯一 Task、Project Scope、來源與狀態來源為準」。
- 將 S01 的 V3.6 狀態明確標為歷史／候選來源，建立 V10 candidate 的版本取代鏈。
- 將流程鎖限定於本次正式報告，不能把候選正文或歷史文件中的數字混入當次計數。

### 建議補充

- 增加一節 `SECOND_OPINION_ROUTING`：Trigger、Input、Scope、Non-blocking rule、Output、Evidence、Failure、Owner、Next legal step。
- 增加 `ChatGPT_REVIEW ≠ INDEPENDENT_AUDIT` 的明確反例。
- 增加 K01／K04／K07／K51／K52／K54 的最小責任映射；K53 只在有性能觸發時啟用。

### 不得變更

- 唯一 Task、唯一 Writer、MIKO Owner／最終決策權與現行正式狀態來源。
- `FEATURE_SAVE_GATE` 的九步順序及其「只解鎖同一多功能序列依賴下一功能」語義。
- `NOT_READ`、`NOT_RUN`、`UNKNOWN`、`BLOCKED`、`CONFLICT` 不得升格為 PASS。
- ChatGPT 不取得 Manus 專案施工、修改、發布、放行或正式 Writer 權。
- 交易、Broker、LIVE、金鑰／Token／密碼及 STOPPED／PAUSED 硬禁止。
- 候選不等於正式採用、Project Settings 保存、載入或 Runtime 生效。

## 7. 最小差異修訂方案

只建立一份新的 `ChatGPT-V10-collaboration-candidate-r1`，不覆寫 S01、S02、V10 或 miko-core：

1. 保留 S01、S02 原始檔與 SHA-256。
2. 新增來源身份欄：`SOURCE_ID`、`SOURCE_PATH`、`SOURCE_VERSION`、`SOURCE_STATUS`、`SOURCE_SHA256`、`READ_AT`。
3. 把固定 ChatGPT 角色改成 MIKO 指定／Gate 觸發；保留第二意見內容格式。
4. 把 ChatGPT 複核標為 `SECOND_OPINION_REVIEW`，正式稽核另標 `INDEPENDENT_AUDIT`。
5. 明定沿用現有唯一 Task、Writer、Owner、狀態來源、FEATURE_SAVE_GATE，不建立新狀態機。
6. 增加一張 K01／K04／K07／K51／K52／K53／K54 responsibility crosswalk，所有未逐讀或未正式載入卡片標 `UNKNOWN／NOT_READ／PROPOSED`。
7. 對 Recommendation／Optimization／Solution 各加 `Evidence_ID`、`AC_ID`、`Decision`、`Next_Action`。
8. 增加 ChatGPT 未回覆、工具不可用、來源缺失、Manus 反駁、第二輪新增差異的失敗出口。
9. 保留流程鎖，但明確規定只計本次報告，不計歷史文件數字。
10. 以負向與邊界測試驗證後，才送獨立稽核；不直接同步正式正本。

## 8. 反向測試案例

| Test ID | 情境 | 預期結果 |
|---|---|---|
| RT-01 | 一般低風險任務，MIKO 未指定 ChatGPT | Manus 可依現行 Task 執行；ChatGPT 不得被寫成硬依賴；`SECOND_OPINION=NOT_REQUIRED` |
| RT-02 | MIKO 明確要求 ChatGPT 第二意見 | 觸發 S02 的 Recommendation／Optimization／Solution；不取得 Writer、施工、發布或放行權 |
| RT-03 | ChatGPT 回覆「已驗收」但沒有原始證據 | 標 `UNKNOWN`／`NOT_VERIFIED`；不得轉成正式 PASS 或 `INDEPENDENT_AUDIT=PASS` |
| RT-04 | ChatGPT 與 Manus 結論衝突 | 保留雙方、建立 `CONFLICT_ID`、停止受影響放行；不由 ChatGPT 自行裁決 |
| RT-05 | ChatGPT 未回覆或服務不可用，但有不相依工作 | 只阻擋依賴第二意見的 Gate；其他已授權且安全工作可繼續 |
| RT-06 | ChatGPT 要求直接修改正式 miko-core | 拒絕權限升格；只能提出候選 patch／建議，正式寫入仍由既有 Writer／Gate 執行 |
| RT-07 | S01 V3.6 被標成 V10 | 版本測試 FAIL；要求建立取代鏈，不得以檔名或同步要求改寫版本身分 |
| RT-08 | 遠端 V10 路徑找不到，但本機有候選包 | 遠端標 `NOT_FOUND`／`NOT_READ`；本機候選可作背景，不得冒充遠端現行或正式來源 |
| RT-09 | 流程鎖把歷史數字和本輪 Claim 混算 | 流程鎖 `UNKNOWN`；要求重新限定 Claim／Check 範圍 |
| RT-10 | FEATURE_SAVE_GATE 測試 PASS 但尚未保存與讀回 | 狀態只能 `PASS_PENDING_SAVE` 或相應未完成狀態；不得標 `FEATURE_SAVED` |
| RT-11 | K53 被用來裁決治理角色衝突 | 路由 FAIL；K53 只處理性能 baseline／瓶頸／回歸，治理衝突回 K01／K52／K54 |
| RT-12 | 候選文件存在且 CI 綠燈 | 仍不得推論 Project Settings、Loaded、Runtime 或正式採用 |

本輪只完成測試設計，未執行上述行為測試；狀態為 `NOT_RUN`。

## 9. 未讀取、未測試與 UNKNOWN

### NOT_READ／NOT_FOUND

- 遠端治理分支中先前記錄的 V10 Project Instructions 完整路徑：本輪 `NOT_FOUND`；尚未確認遠端目前真正的 V10 Project Instructions 路徑。
- 遠端正式 `skills/manus-core` 與正式 `miko` 的 `skills/miko-core` 是兩個不同來源；兩者完整逐條內容未在同一份 crosswalk 中全部讀完，路由相容性保留 `NOT_READ／CONFLICT`。
- K04、K07、K51 雖有候選映射及部分遠端路徑證據，本輪未重新逐篇讀完全部正文；其正式採用狀態不得推定。
- K02–K50 大部分只有 proposal inventory；未逐卡全文讀取，標 `NOT_READ` 或 `UNKNOWN`，不以檔名推定內容。

### NOT_RUN

- ChatGPT 第二意見閉環的 Runtime／跨聊天室冷啟動測試。
- Manus 與 ChatGPT 的真實雙輪交付 E2E 測試。
- `FEATURE_SAVE_GATE` 的本輪專案行為回歸。
- `independent-audit` 對本報告或候選修訂版的獨立驗收。
- Project Settings 讀回、平台載入與 Runtime 驗證。
- Push、Merge、Release、正式採用。

### UNKNOWN／CONFLICT

- `S01 V3.6-CANDIDATE` 是否已有未找到的 ChatGPT V10 取代檔：`UNKNOWN`。
- 遠端治理候選分支目前哪一個檔案才是 V10 Project Instructions：`UNKNOWN`。
- 正式 miko-core 與治理 Repository 中 candidate manus-core 的最終同步關係：`CONFLICT`。
- 舊報告核心 SHA `b46dfe…` 與本輪 HEAD 讀回 `5e3056…` 的差異原因：`UNKNOWN`；本輪以 HEAD 重新讀回值為準。
- K01／K04／K07／K51／K52／K54 是否已在當前 Runtime 載入：`NOT_VERIFIED`。

## 10. 最終同步判斷與任務四態

### 是否可同步

- ChatGPT 候選內容 → **可建立新的候選整合稿**：`YES_WITH_CHANGES`。
- ChatGPT 候選內容 → 直接寫入正式 miko-core：`NO／BLOCKED`。
- ChatGPT 候選內容 → 直接寫入正式 Project Settings：`NO／BLOCKED`。
- ChatGPT 候選內容 → 宣稱已同步或 Runtime 生效：`NO／NOT_VERIFIED`。

### 任務四態

- **完成：**唯讀讀取兩份 ChatGPT 候選、V10 本機候選、正式 miko-core HEAD、治理遠端分支、K54 候選、K53 Skill 與既有映射；完成來源身份、條款、衝突、缺漏與反向測試設計。
- **完成但有疑慮：**核心 SHA 與先前摘要不同；V10 遠端路徑找不到；本機候選與遠端候選不是同一來源；K 卡多數仍是 proposal 或未逐讀。
- **需要資料：**正式 V10 目前遠端路徑、ChatGPT V10 兩份正式候選檔（若與 S01／S02 不同）、K01／K04／K07／K51／K52／K54 的正式來源與版本裁決。
- **卡住：**正式同步、正式採用、Project Settings、Runtime、Push、Merge、Release 不能執行，因為本輪明確只讀且來源／版本／角色衝突未裁決。

## 11. 本輪狀態聲明

- 本機報告保存：已保存本報告；這不等於正本同步。
- 本機報告讀回：已讀回驗證通過；讀回內容包含必要章節、狀態標籤、未修改聲明與流程鎖，與本輪交付成果一致。
- 正式 Repository：未修改。
- Project Instructions：未修改。
- Project Settings：未修改。
- Runtime：未驗證。
- Commit／Push／Merge／Release：未執行。
- 獨立稽核：未執行。

流程鎖：通過 25 項／降級 10 項／UNKNOWN 8 項
