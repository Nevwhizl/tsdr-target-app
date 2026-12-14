import pytest

from app.catalog import UnknownProductError, get_product, in_stock


def test_get_product():
    assert get_product("A100").price == 100


def test_unknown_product_raises():
    with pytest.raises(UnknownProductError):
        get_product("ZZZ")


def test_in_stock_allows_exact_stock():
    assert in_stock("C999", 2) is True


def test_in_stock_rejects_more_than_stock():
    assert in_stock("C999", 3) is False
