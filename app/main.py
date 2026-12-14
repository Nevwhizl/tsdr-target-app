"""TSDR 目標 App：簡易購物車與報價 API。"""
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.catalog import PRODUCTS, UnknownProductError, in_stock
from app.pricing import LineItem, quote
from app.schemas import ProductOut, QuoteRequest, QuoteResponse

HERE = Path(__file__).resolve().parent
app = FastAPI(title="TSDR Target App")
app.mount("/static", StaticFiles(directory=HERE / "static"), name="static")
templates = Jinja2Templates(directory=HERE / "templates")


@app.get("/api/products", response_model=list[ProductOut])
def list_products():
    return [ProductOut(**vars(p)) for p in PRODUCTS.values()]


@app.post("/api/quote", response_model=QuoteResponse)
def create_quote(req: QuoteRequest):
    try:
        for item in req.items:
            if not in_stock(item.sku, item.qty):
                raise HTTPException(status_code=409, detail=f"庫存不足：{item.sku}")
        q = quote([LineItem(i.sku, i.qty) for i in req.items], req.discount_code)
    except UnknownProductError as e:
        raise HTTPException(status_code=404, detail=f"找不到商品：{e.args[0]}") from None
    return QuoteResponse(subtotal=q.subtotal, discount=q.discount, tax=q.tax, total=q.total)


@app.get("/", response_class=HTMLResponse)
def cart_page(request: Request):
    return templates.TemplateResponse(request, "cart.html", {"products": list(PRODUCTS.values())})
