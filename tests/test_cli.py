"""Tests for pricebook.cli against a temp data file."""

from pricebook.cli import main


def _invoke(argv, tmp_path):
    return main(["--data", str(tmp_path / "prices.json")] + argv)


def test_add_then_list(tmp_path, capsys):
    data = str(tmp_path / "prices.json")
    assert _invoke(["add", "--store", "Walmart", "--item", "Milk", "--price", "4.99", "--size", "128", "--unit", "oz"], tmp_path) == 0
    out = capsys.readouterr().out
    assert "Milk" in out and "Walmart" in out

    assert _invoke(["list"], tmp_path) == 0
    out = capsys.readouterr().out
    assert "Milk" in out


def test_compare_reports_cheapest_first_and_best_deal(tmp_path, capsys):
    _invoke(["add", "--store", "A", "--item", "Beans", "--price", "10.00", "--size", "10", "--unit", "oz"], tmp_path)
    _invoke(["add", "--store", "B", "--item", "Beans", "--price", "8.00", "--size", "20", "--unit", "oz"], tmp_path)
    assert _invoke(["compare", "Beans"], tmp_path) == 0
    out = capsys.readouterr().out
    assert "Best deal: B at $0.40/oz" in out
    b_pos = out.index("B")
    a_pos = out.index("A")
    assert b_pos < a_pos


def test_sales_flags_below_usual(tmp_path, capsys):
    _invoke(["add", "--store", "Walmart", "--item", "Bread", "--price", "2.99", "--size", "24", "--unit", "oz", "--usual-price", "3.49"], tmp_path)
    assert _invoke(["sales", "Bread"], tmp_path) == 0
    out = capsys.readouterr().out
    assert "SALE" in out and "Bread" in out


def test_sales_none_when_above_usual(tmp_path, capsys):
    _invoke(["add", "--store", "Walmart", "--item", "Bread", "--price", "3.99", "--size", "24", "--unit", "oz", "--usual-price", "3.49"], tmp_path)
    assert _invoke(["sales", "Bread"], tmp_path) == 0
    out = capsys.readouterr().out
    assert "No sales detected" in out
