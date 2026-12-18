def calculate_total(items: list[dict], discount_pct: float = 0.0, tax_rate: float = 0.13) -> float:
    subtotal = 0.0
    for item in items:
        subtotal += item["price"] * item["qty"]

    # Bug: no clamping on discount_pct (negative values raise total, >100 goes negative)
    discounted = subtotal * (1 - discount_pct / 100.0)
    total = discounted * (1 + tax_rate)
    return round(total, 2)
