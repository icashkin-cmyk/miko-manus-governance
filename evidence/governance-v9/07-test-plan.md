# v9 測試計畫

1. 結構／存在性：v8、v9、封存副本存在，封存與 v8 byte-identical。
2. 正例：v9 標頭、CANDIDATE、NOT_ADOPTED、NOT_VERIFIED 與 §11.1–§11.10 存在。
3. 反例／邊界：不得出現 ADOPTED、Runtime VERIFIED、已直接推 main、正式 Release 已完成。
4. 衝突保留：FEATURE_SAVE_GATE、SELF_ACCEPTED、INDEPENDENT_AUDIT_NOT_RUN、STOPPED_BY_USER、PAUSED_BY_USER、敏感值限制、Merge／Release 限制存在。
5. 回復：以 archive v8 複製到暫存路徑，SHA-256 與工作副本 v8 相同。
6. 差異：保存完整 v8→v9 diff，Exit Code 1 解讀為「文件不同」的預期結果。
7. 保存後讀回：Commit、Push 後重新 fetch、讀回文件與 SHA-256。
8. 獨立稽核／Runtime：本次 NOT_RUN／NOT_VERIFIED，不升格 PASS。
