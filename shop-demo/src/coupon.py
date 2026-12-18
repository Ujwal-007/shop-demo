PROMOS = {
    "SAVE10": 10.0,
    "WELCOME20": 20.0,
}


def get_discount(code: str | None) -> float:
    if not code:
        return 0.0
    return PROMOS.get(code, 0.0)
