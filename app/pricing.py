"""訂單計價。

規格（見 README「計價規則」）：
1. 小計 = Σ 單價 × 數量
2. 折扣 = 小計 × 折扣率（折扣碼不分大小寫、忽略前後空白；未知折扣碼視為無折扣），四捨五入到整數元
3. 稅金 = (小計 − 折扣) × 稅率，四捨五入到整數元
4. 總金額 = 小計 − 折扣 + 稅金
"""
import json
from dataclasses import dataclass
from pathlib import Path

from app.catalog import get_product

_CONFIG_PATH = Path(__file__).resolve().parent.parent / "config" / "settings.json"
_CONFIG = json.loads(_CONFIG_PATH.read_text(encoding="utf-8"))
TAX_RATE: float = _CONFIG["tax_rate"]
DISCOUNT_CODES: dict[str, float] = _CONFIG["discount_codes"]


@dataclass(frozen=True)
class LineItem:
    sku: str
    qty: int


@dataclass(frozen=True)
class Quote:
    subtotal: int
    discount: int
    tax: int
    total: int


def _round(amount: float) -> int:
    """四捨五入到整數元（不用 Python 的銀行家捨入）。"""
    return int(amount + 0.5)


def discount_rate(code: str | None) -> float:
    if code:
        return DISCOUNT_CODES.get(code.strip().upper(), 0.0)
    return 0.0


def quote(items: list[LineItem], discount_code: str | None = None) -> Quote:
    subtotal = sum(get_product(i.sku).price * i.qty for i in items)
    discount = _round(subtotal * discount_rate(discount_code))
    taxable = subtotal - discount
    tax = _round(taxable * TAX_RATE)
    total = taxable + tax
    return Quote(subtotal=subtotal, discount=discount, tax=tax, total=total)
