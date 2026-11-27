"""Tests for pricebook.math — pure, offline math."""

import pytest

from pricebook.math import (
    build_unit_price,
    is_sale,
    rank_by_unit_price,
    savings_per_unit,
    unit_price,
)


def test_unit_price_basic():
    assert unit_price(5.99, 40) == 0.1497


def test_unit_price_rounds_to_four_decimals():
    assert unit_price(1.00, 3) == 0.3333


def test_unit_price_zero_size_raises():
    with pytest.raises(ValueError):
        unit_price(5.0, 0)


def test_unit_price_negative_size_raises():
    with pytest.raises(ValueError):
        unit_price(5.0, -1)


def test_unit_price_negative_price_raises():
    with pytest.raises(ValueError):
        unit_price(-1.0, 10)


def test_build_unit_price_record():
    record = build_unit_price("Peanut Butter", "Walmart", 5.99, 40, "oz")
    assert record.item == "Peanut Butter"
    assert record.store == "Walmart"
    assert record.price_per_unit == 0.1497


def test_is_sale_true_when_below_usual():
    assert is_sale(4.49, 5.99) is True


def test_is_sale_false_when_equal():
    assert is_sale(5.99, 5.99) is False


def test_is_sale_false_when_above_usual():
    assert is_sale(6.99, 5.99) is False


def test_is_sale_invalid_inputs_raise():
    with pytest.raises(ValueError):
        is_sale(-1.0, 5.0)
    with pytest.raises(ValueError):
        is_sale(1.0, 0)


def test_savings_per_unit():
    assert savings_per_unit(5.99, 4.49, 40) == 0.0374


def test_savings_per_unit_zero_size_raises():
    with pytest.raises(ValueError):
        savings_per_unit(5.0, 4.0, 0)


def test_rank_by_unit_price_cheapest_first():
    records = [
        build_unit_price("X", "A", 10.0, 10, "oz"),  # 1.00/oz
        build_unit_price("X", "B", 8.0, 20, "oz"),    # 0.40/oz
        build_unit_price("X", "C", 6.0, 10, "oz"),    # 0.60/oz
    ]
    ranked = rank_by_unit_price(records)
    assert [r.store for r in ranked] == ["B", "C", "A"]
