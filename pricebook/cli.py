"""Command-line interface for the grocery price book."""

from __future__ import annotations

import argparse
import sys
from datetime import date

from .math import (
    build_unit_price,
    format_price,
    is_sale,
    savings_per_unit,
)
from .storage import PriceEntry, PriceStore


def _store_for(path: str) -> PriceStore:
    return PriceStore(path)


def _add_entry(args: argparse.Namespace) -> int:
    store = _store_for(args.data)
    entry = PriceEntry(
        store=args.store,
        item=args.item,
        price=args.price,
        size=args.size,
        unit=args.unit,
        date=args.date or str(date.today()),
        usual_price=args.usual_price,
    )
    store.add(entry)
    print(f"Logged {args.item} at {args.store}: {format_price(args.price)} for {args.size} {args.unit}")
    return 0


def _list_entries(args: argparse.Namespace) -> int:
    store = _store_for(args.data)
    entries = store.load()
    if not entries:
        print("No price entries yet. Add one with: pricebook add ...")
        return 0
    for entry in entries:
        usual = f", usual {format_price(entry.usual_price)}" if entry.usual_price else ""
        print(
            f"{entry.id}. {entry.item} @ {entry.store}: {format_price(entry.price)} "
            f"for {entry.size} {entry.unit} on {entry.date}{usual}"
        )
    return 0


def _compare(args: argparse.Namespace) -> int:
    store = _store_for(args.data)
    entries = store.find_by_item(args.item)
    if not entries:
        print(f"No entries found for '{args.item}'.")
        return 0
    priced = [
        (entry, build_unit_price(entry.item, entry.store, entry.price, entry.size, entry.unit))
        for entry in entries
    ]
    priced.sort(key=lambda pair: pair[1].price_per_unit)
    print(f"Unit-price comparison for '{args.item}' (cheapest first):")
    for entry, record in priced:
        usual = entry.usual_price
        sale_tag = ""
        if usual is not None and usual > 0:
            try:
                on_sale = is_sale(entry.price, usual)
                if on_sale:
                    save = savings_per_unit(usual, entry.price, entry.size)
                    sale_tag = f"  [SALE: {format_price(save)}/{entry.unit} cheaper than usual {format_price(usual)}]"
            except ValueError:
                pass
        print(
            f"  {record.store}: {format_price(record.price)} for {record.size} {record.unit} = "
            f"{format_price(record.price_per_unit)}/{record.unit}{sale_tag}"
        )
    best = priced[0][1]
    print(f"Best deal: {best.store} at {format_price(best.price_per_unit)}/{best.unit}")
    return 0


def _sales(args: argparse.Namespace) -> int:
    store = _store_for(args.data)
    entries = store.find_by_item(args.item)
    if not entries:
        print(f"No entries found for '{args.item}'.")
        return 0
    found = False
    for entry in entries:
        usual = entry.usual_price
        if usual is None or usual <= 0:
            continue
        try:
            if is_sale(entry.price, usual):
                save = savings_per_unit(usual, entry.price, entry.size)
                print(
                    f"SALE: {entry.item} at {entry.store}: {format_price(entry.price)} "
                    f"vs usual {format_price(usual)} ({format_price(save)}/{entry.unit} cheaper)"
                )
                found = True
        except ValueError:
            continue
    if not found:
        print(f"No sales detected for '{args.item}'.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pricebook",
        description="Log grocery prices across stores, compute unit prices, and flag real sales. Local JSON storage only.",
    )
    parser.add_argument("--data", default="prices.json", help="Path to the local JSON data file (default: prices.json)")

    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Log a price for an item at a store")
    p_add.add_argument("--store", required=True, help="Store name, e.g. Walmart")
    p_add.add_argument("--item", required=True, help="Item name, e.g. Peanut Butter")
    p_add.add_argument("--price", required=True, type=float, help="Price paid")
    p_add.add_argument("--size", required=True, type=float, help="Package size, e.g. 40")
    p_add.add_argument("--unit", required=True, help="Unit of measure, e.g. oz")
    p_add.add_argument("--date", help="Date (YYYY-MM-DD); defaults to today")
    p_add.add_argument("--usual-price", type=float, default=None, help="Usual price for sale detection")
    p_add.set_defaults(func=_add_entry)

    p_list = sub.add_parser("list", help="List all logged price entries")
    p_list.set_defaults(func=_list_entries)

    p_compare = sub.add_parser("compare", help="Compare unit prices across stores for an item")
    p_compare.add_argument("item", help="Item name to compare")
    p_compare.set_defaults(func=_compare)

    p_sales = sub.add_parser("sales", help="Flag entries below their usual price for an item")
    p_sales.add_argument("item", help="Item name to check for sales")
    p_sales.set_defaults(func=_sales)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
