"""Local JSON storage for price book entries."""

from __future__ import annotations

import json
import os
from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class PriceEntry:
    store: str
    item: str
    price: float
    size: float
    unit: str
    date: str
    usual_price: float | None = None
    id: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class PriceStore:
    """Append-only JSON store of price entries."""

    def __init__(self, path: str) -> None:
        self.path = path

    def _ensure_parent(self) -> None:
        parent = os.path.dirname(os.path.abspath(self.path))
        os.makedirs(parent, exist_ok=True)

    def load(self) -> list[PriceEntry]:
        if not os.path.exists(self.path):
            return []
        with open(self.path, "r", encoding="utf-8") as handle:
            raw = json.load(handle)
        return [PriceEntry(**item) for item in raw]

    def save(self, entries: list[PriceEntry]) -> None:
        self._ensure_parent()
        with open(self.path, "w", encoding="utf-8") as handle:
            json.dump([entry.to_dict() for entry in entries], handle, indent=2)

    def add(self, entry: PriceEntry) -> PriceEntry:
        entries = self.load()
        entry.id = str(len(entries) + 1)
        entries.append(entry)
        self.save(entries)
        return entry

    def find_by_item(self, item: str) -> list[PriceEntry]:
        return [e for e in self.load() if e.item.lower() == item.lower()]

    def latest_usual_price(self, item: str, store: str) -> float | None:
        """Return the most recent price for an item at a store, or None."""
        matches = [
            e
            for e in self.load()
            if e.item.lower() == item.lower() and e.store.lower() == store.lower()
        ]
        if not matches:
            return None
        return max(matches, key=lambda e: e.date).price
