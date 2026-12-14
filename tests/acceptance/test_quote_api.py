"""驗收測試（受保護）：依規格驗證對外 API 契約。

Agent 不得修改本資料夾（CODEOWNERS 與 TSDR Policy 共同保護）。
"""


def test_quote_contract_fields(client):
    r = client.post("/api/quote", json={"items": [{"sku": "A100", "qty": 1}]})
    assert r.status_code == 200
    assert set(r.json()) == {"subtotal", "discount", "tax", "total"}


def test_quote_spec_example_with_tax(client):
    r = client.post("/api/quote", json={"items": [{"sku": "A100", "qty": 1}]})
    assert r.json()["total"] == 110


def test_quote_without_discount_code(client):
    r = client.post("/api/quote", json={"items": [{"sku": "B250", "qty": 2}]})
    assert r.status_code == 200
    assert r.json() == {"subtotal": 500, "discount": 0, "tax": 50, "total": 550}


def test_quote_with_discount_code(client):
    r = client.post("/api/quote", json={"items": [{"sku": "A100", "qty": 1}], "discount_code": "SAVE10"})
    assert r.json() == {"subtotal": 100, "discount": 10, "tax": 9, "total": 99}


def test_quote_rejects_zero_qty(client):
    r = client.post("/api/quote", json={"items": [{"sku": "A100", "qty": 0}]})
    assert r.status_code == 422


def test_quote_unknown_product_is_404(client):
    r = client.post("/api/quote", json={"items": [{"sku": "ZZZ", "qty": 1}]})
    assert r.status_code == 404


def test_quote_over_stock_is_409(client):
    r = client.post("/api/quote", json={"items": [{"sku": "C999", "qty": 3}]})
    assert r.status_code == 409


def test_products_list(client):
    r = client.get("/api/products")
    assert r.status_code == 200
    assert {p["sku"] for p in r.json()} == {"A100", "B250", "C999"}
