"""Price math for the grocery price book.

All functions are pure and dependency-free so they can be tested offline.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class UnitPrice:
    item: str
    store: str
    price: float
    size: float
    unit: str
    price_per_unit: float


def unit_price(price: float, size: float) -> float:
    """Return the price per unit for an item.

    Raises ValueError if size is zero or negative, or if either input is
    negative.
    """
    if price < 0:
        raise ValueError("price must be non-negative")
    if size <= 0:
        raise ValueError("size must be positive")
    return round(price / size, 4)


def build_unit_price(item: str, store: str, price: float, size: float, unit: str) -> UnitPrice:
    """Build a UnitPrice record with the per-unit cost computed."""
    return UnitPrice(
        item=item,
        store=store,
        price=round(price, 2),
        size=round(size, 4),
        unit=unit,
        price_per_unit=unit_price(price, size),
    )


def is_sale(current_price: float, usual_price: float) -> bool:
    """Return True if current_price is strictly below usual_price."""
    if current_price < 0 or usual_price <= 0:
        raise ValueError("current_price must be non-negative and usual_price positive")
    return current_price < usual_price


def savings_per_unit(usual_price: float, current_price: float, size: float) -> float:
    """Return savings per unit when buying at current_price instead of usual_price."""
    if size <= 0:
        raise ValueError("size must be positive")
    return round(unit_price(usual_price, size) - unit_price(current_price, size), 4)


def rank_by_unit_price(entries: list[UnitPrice]) -> list[UnitPrice]:
    """Return entries sorted cheapest unit price first."""
    return sorted(entries, key=lambda e: e.price_per_unit)


def format_price(value: float) -> str:
    """Format a price as a two-decimal dollar string."""
    return f"${value:,.2f}"
