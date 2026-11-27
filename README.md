# Grocery Price Book CLI

A local-first Python command-line tool for shoppers who want to log prices across stores,
compute unit prices, and flag real sales. Data stays in a local JSON file — no accounts,
no API keys, no cloud, works offline.

Built by **Asdale Dynamics, LLC** as a beginner-friendly, practical tool for everyday
budget-conscious shoppers. MIT licensed.

## Problem it solves

Stores sell the same item in different package sizes at different prices, so a lower
sticker price is not always the better deal. A 40 oz jar at $5.99 and a 28 oz jar at
$4.49 require mental math to compare, and shoppers rarely track past prices to know if
a "sale" is really a deal.

The price book logs each purchase (store, item, price, size, unit, date), computes the
price per unit across stores, ranks results cheapest-first, and flags entries priced
below the usual price you have logged.

## Install

No installation is required. Run directly from the repository:

```bash
python3 -m pricebook --help
```

Or run the module file directly:

```bash
python3 pricebook/cli.py --help
```

## Usage

All commands are copy-paste ready. The `--data` option controls the local JSON storage
file (default: `prices.json` in the current folder).

### Log a price

```bash
python3 -m pricebook add --store Walmart --item "Peanut Butter" --price 5.99 --size 40 --unit oz
```

Log the same item at another store:

```bash
python3 -m pricebook add --store Target --item "Peanut Butter" --price 4.49 --size 28 --unit oz
```

Record a usual price so future checks can flag sales:

```bash
python3 -m pricebook add --store Walmart --item Bread --price 3.49 --size 24 --unit oz --usual-price 3.49 --date 2026-01-01
```

### List all logged entries

```bash
python3 -m pricebook list
```

### Compare unit prices across stores for one item

```bash
python3 -m pricebook compare "Peanut Butter"
```

Output shows each store's price per unit, cheapest first, and flags any entry below its
usual price as a sale.

### Flag real sales for an item

```bash
python3 -m pricebook sales Bread
```

Only entries logged with a `--usual-price` (or previously logged at that store) are
checked, so sales are flagged against your own price history, not against guesswork.

### Use a custom data file

```bash
python3 -m pricebook --data my-groceries.json add --store Kroger --item Milk --price 4.29 --size 128 --unit oz
```

## Example session

```bash
$ python3 -m pricebook add --store Walmart --item "Peanut Butter" --price 5.99 --size 40 --unit oz
Logged Peanut Butter at Walmart: $5.99 for 40 oz

$ python3 -m pricebook add --store Target --item "Peanut Butter" --price 4.49 --size 28 --unit oz
Logged Peanut Butter at Target: $4.49 for 28 oz

$ python3 -m pricebook compare "Peanut Butter"
Unit-price comparison for 'Peanut Butter' (cheapest first):
  Target: $4.49 for 28 oz = $0.16/oz
  Walmart: $5.99 for 40 oz = $0.15/oz
Best deal: Walmart at $0.15/oz
```

## Run the tests

Tests use pytest and run fully offline with no network or secrets:

```bash
python3 -m pytest
```

## Requirements

- Python 3.9+
- pytest (for tests only)

No external runtime dependencies.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

Credit: This tool was created by **Asdale Dynamics, LLC** (Dylan Asdale, Indiana) —
plain English, practical tools for everyday life. Learn more at dylanasdale.github.io.
