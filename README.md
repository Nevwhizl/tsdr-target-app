# tsdr-target-app

TSDR Agent 的維護標的：一個簡易購物車與報價 API。用來注入已知根因的故障，評估 Agent 的診斷與修復能力。**不是正式產品，資料全為虛構。**

## 計價規則（規格）
1. 小計 = Σ 單價 × 數量
2. 折扣 = 小計 × 折扣率（折扣碼不分大小寫、忽略前後空白；未知折扣碼視為無折扣），四捨五入到整數元
3. 稅金 = (小計 − 折扣) × 稅率（10%），四捨五入到整數元
4. 總金額 = 小計 − 折扣 + 稅金
5. 數量 1–99；超過庫存回 409；未知商品回 404

## API
- `GET /api/products`
- `POST /api/quote`：`{"items":[{"sku":"A100","qty":1}],"discount_code":"SAVE10"}` → `{"subtotal","discount","tax","total"}`
- `GET /`：購物車頁面

## 測試
| 資料夾 | 內容 | Agent 可否修改 |
|---|---|---|
| `tests/unit/` | 單元測試（回歸） | 否 |
| `tests/acceptance/` | 受保護驗收測試（API 契約與規格） | 否（CODEOWNERS） |
| `tests/e2e/` | Playwright 頁面測試 | 否 |

```bash
pip install -r requirements-dev.txt
python -m playwright install chromium
pytest
```

## 受保護路徑
`tests/acceptance/`、`config/`、`.github/`（見 `.github/CODEOWNERS`）。
