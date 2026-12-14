"""API 的請求與回應格式（對外契約，改名或刪欄位都會破壞前端與呼叫端）。"""
from pydantic import BaseModel, ConfigDict, Field


class OrderItem(BaseModel):
    model_config = ConfigDict(extra="forbid")
    sku: str = Field(min_length=1, max_length=20)
    qty: int = Field(ge=1, le=99)


class QuoteRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    items: list[OrderItem] = Field(min_length=1, max_length=50)
    discount_code: str | None = Field(default=None, max_length=32)


class QuoteResponse(BaseModel):
    subtotal: int
    discount: int
    tax: int
    total: int


class ProductOut(BaseModel):
    sku: str
    name: str
    price: int
    stock: int
