"""購物車頁面的端對端測試（Playwright，無頭瀏覽器）。"""
from playwright.sync_api import Page, expect


def test_cart_shows_total_with_tax(page: Page, live_server):
    page.goto(live_server + "/")
    page.fill("#qty-A100", "1")
    page.click("#calc")
    expect(page.locator("#subtotal")).to_have_text("NT$ 100")
    expect(page.locator("#tax")).to_have_text("NT$ 10")
    expect(page.locator("#total")).to_have_text("NT$ 110")


def test_cart_applies_discount_code(page: Page, live_server):
    page.goto(live_server + "/")
    page.fill("#qty-A100", "1")
    page.fill("#discount-code", "save10")
    page.click("#calc")
    expect(page.locator("#discount")).to_have_text("NT$ 10")
    expect(page.locator("#total")).to_have_text("NT$ 99")


def test_cart_requires_an_item(page: Page, live_server):
    page.goto(live_server + "/")
    page.click("#calc")
    expect(page.locator("#error")).to_have_text("請至少選擇一項商品")
