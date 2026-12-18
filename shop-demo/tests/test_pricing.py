from src.pricing import calculate_total


def test_basic_total():
    items = [{"price": 100.0, "qty": 2}]
    assert calculate_total(items, discount_pct=10, tax_rate=0.0) == 180.0
