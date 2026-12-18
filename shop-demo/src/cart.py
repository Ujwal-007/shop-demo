def add_to_cart(cart: dict[str, int], sku: str, qty: int) -> dict[str, int]:
    # Bug: doesn't reject qty <= 0, so items can be removed or corrupted silently
    cart[sku] = cart.get(sku, 0) + qty
    return cart


def checkout_summary(cart: dict[str, int], catalog: dict[str, float]) -> dict:
    items = []
    for sku, qty in cart.items():
        # Bug: KeyError if a stale SKU is still in cart
        items.append({"sku": sku, "qty": qty, "price": catalog[sku]})
    return {"items": items, "count": sum(qty for _, qty in cart.items())}
