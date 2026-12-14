"""商品目錄與庫存（示範用的固定資料）。"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: int   # 新台幣，整數元
    stock: int


PRODUCTS: dict[str, Product] = {
    "A100": Product("A100", "筆記本", 100, 10),
    "B250": Product("B250", "原子筆組", 250, 5),
    "C999": Product("C999", "桌燈", 999, 2),
}


class UnknownProductError(KeyError):
    pass


def get_product(sku: str) -> Product:
    try:
        return PRODUCTS[sku]
    except KeyError:
        raise UnknownProductError(sku) from None


def in_stock(sku: str, qty: int) -> bool:
    """庫存是否足夠：qty 必須小於或等於庫存量。"""
    return qty <= get_product(sku).stock
