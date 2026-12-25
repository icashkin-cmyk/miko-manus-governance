# DGHP 旅遊＋美食互動查詢台

路徑：`/dghp-travel-stay-commerce/`

## 第一版範圍

本版本是純前端互動原型，使用內嵌 Mock 示範資料，不接入 Google Places、TDX、CWA，也不宣稱即時營業、空房、交通或評論已核驗。提供目的地查詢、住宿／景點／餐飲卡片、美食分類、行程時間軸、節點刪除與排序、餐期 Plan A／Plan B、預算摘要、LocalStorage 保存、JSON 匯出／匯入、LINE 文字匯出與 Google Maps 外部搜尋連結。

## 設計決策

- 視覺：米白背景、深墨綠文字、琥珀色操作色，採 editorial 旅遊工具方向。
- 內容狀態：所有資料卡與頁尾均明示 `Mock 示範資料／非即時核驗`。
- 領域邊界：旅遊行程為主；餐飲只作行程節點，不做未經來源支持的「必吃／首選／第一名／必點」斷言。
- 風險控制：未知資料不填成 0；本版本不執行預約、付款或對外聯絡。

## 本機測試

```bash
python3 -m http.server 4173 --directory dghp-travel-stay-commerce
```

可使用 `window.DGHP_TEST` 進行前端互動煙霧測試。正式部署狀態須以 GitHub Pages 公開網址與 workflow 實際讀回為準。
