STATUS
======

What was built
--------------
A local-first Python CLI grocery price book for shoppers. It logs prices across stores,
computes unit prices, ranks stores cheapest-first, and flags real sales against a logged
usual price. All data stays in a local JSON file; no accounts, API keys, or network.

Files
-----
- idea.md            Product decision record (VERDICT: BUILD)
- pricebook/cli.py   argparse CLI: add, list, compare, sales
- pricebook/math.py  Pure unit-price, sale, and savings math
- pricebook/storage.py  Local JSON append-only store (PriceStore)
- pricebook/__main__.py  `python3 -m pricebook` entry point
- pricebook/__init__.py  Package init exposing main()
- tests/test_math.py   Offline math tests
- tests/test_storage.py  JSON storage tests with temp files
- tests/test_cli.py    CLI end-to-end tests against temp data files
- README.md          Usage section with copy-paste commands; credits Asdale Dynamics, LLC
- LICENSE            MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- .gitignore         Cache and local data file exclusions

How to run
----------
From the project folder:

    python3 -m pricebook --help

Log a price:

    python3 -m pricebook add --store Walmart --item "Peanut Butter" --price 5.99 --size 40 --unit oz

Compare unit prices across stores:

    python3 -m pricebook compare "Peanut Butter"

Flag real sales for an item:

    python3 -m pricebook sales Bread

List all entries:

    python3 -m pricebook list

Use a custom data file:

    python3 -m pricebook --data my-groceries.json add --store Kroger --item Milk --price 4.29 --size 128 --unit oz

Requirements: Python 3.9+. Tests require pytest.

Verification results
--------------------
- `python3 -m pytest`: 24 passed (16 math/storage/CLI unit tests + CLI integration tests), runs fully offline.
- Manual smoke test: `add`, `compare`, `sales`, `list` all ran successfully against a temp JSON file; sale flagged correctly ($2.99 vs usual $3.49).
- `python3 -m pricebook --help` renders the full CLI interface.
- No TODOs, stubs, or placeholder content in the repository.
- No .github/workflows files, no secrets, no API keys, no personal data.
- Git initialized and committed as Dylan Asdale <dylanasdale@users.noreply.github.com> with a plain commit message (no Co-authored-by trailer). Not pushed; no remote created.

Known gaps
----------
- Sale detection only flags entries logged with a `--usual-price`; without it, no sale can be detected for that entry.
- Single local JSON file: no concurrent-write locking or sync across devices.
- No graphical interface; CLI only.
