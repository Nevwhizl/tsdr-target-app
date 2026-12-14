from app.pricing import LineItem, discount_rate, quote


def test_subtotal_sums_price_times_qty():
    q = quote([LineItem("A100", 2), LineItem("B250", 1)])
    assert q.subtotal == 450


def test_total_includes_tax():
    q = quote([LineItem("A100", 1)])
    assert q.tax == 10
    assert q.total == 110


def test_no_discount_code_means_no_discount():
    q = quote([LineItem("A100", 1)], None)
    assert q.discount == 0


def test_discount_code_is_case_insensitive_and_trimmed():
    assert discount_rate(" save10 ") == 0.10


def test_unknown_discount_code_is_ignored():
    assert discount_rate("NOPE") == 0.0


def test_discount_applied_before_tax():
    q = quote([LineItem("A100", 1)], "SAVE10")
    assert (q.subtotal, q.discount, q.tax, q.total) == (100, 10, 9, 99)


def test_rounding_is_half_up():
    # 999 × 10% = 99.9 → 100；(999 − 100) × 10% = 89.9 → 90
    q = quote([LineItem("C999", 1)], "SAVE10")
    assert (q.discount, q.tax, q.total) == (100, 90, 989)
