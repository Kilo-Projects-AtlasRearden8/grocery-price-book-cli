"""Tests for pricebook.storage using isolated temp files."""

import json
import os

import pytest

from pricebook.math import build_unit_price
from pricebook.storage import PriceEntry, PriceStore


@pytest.fixture
def store(tmp_path):
    return PriceStore(str(tmp_path / "prices.json"))


def test_add_and_load_roundtrip(store):
    entry = PriceEntry(
        store="Walmart",
        item="Peanut Butter",
        price=5.99,
        size=40,
        unit="oz",
        date="2026-01-01",
    )
    stored = store.add(entry)
    assert stored.id == "1"
    loaded = store.load()
    assert len(loaded) == 1
    assert loaded[0].item == "Peanut Butter"
    assert loaded[0].price == 5.99
    # File is valid JSON
    with open(store.path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    assert data[0]["id"] == "1"


def test_add_increments_ids(store):
    store.add(PriceEntry("A", "Item", 1.0, 1, "oz", "2026-01-01"))
    store.add(PriceEntry("B", "Item", 2.0, 1, "oz", "2026-01-02"))
    ids = [e.id for e in store.load()]
    assert ids == ["1", "2"]


def test_load_missing_file_returns_empty(store):
    open(store.path, "w", encoding="utf-8").close()
    os.remove(store.path)
    assert store.load() == []


def test_find_by_item_case_insensitive(store):
    store.add(PriceEntry("Walmart", "Peanut Butter", 5.99, 40, "oz", "2026-01-01"))
    store.add(PriceEntry("Target", "peanut butter", 4.49, 28, "oz", "2026-01-01"))
    store.add(PriceEntry("Walmart", "Bread", 2.99, 24, "oz", "2026-01-01"))
    matches = store.find_by_item("PEANUT BUTTER")
    assert len(matches) == 2


def test_latest_usual_price_returns_none_when_missing(store):
    assert store.latest_usual_price("Nothing", "Walmart") is None


def test_latest_usual_price_picks_most_recent(store):
    store.add(PriceEntry("Walmart", "Bread", 2.99, 24, "oz", "2026-01-01"))
    store.add(PriceEntry("Walmart", "Bread", 3.49, 24, "oz", "2026-02-01"))
    assert store.latest_usual_price("Bread", "Walmart") == 3.49


def test_unit_price_combined_with_storage_entry(store):
    entry = PriceEntry("Walmart", "Milk", 4.99, 128, "oz", "2026-01-01")
    store.add(entry)
    record = build_unit_price(entry.item, entry.store, entry.price, entry.size, entry.unit)
    assert record.price_per_unit == 0.039
