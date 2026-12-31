"""Starter contract: total in toman. Extend this on a feature branch."""


def total(prices):
    if any(price < 0 for price in prices):
        raise ValueError("negative price")
    return sum(prices)
