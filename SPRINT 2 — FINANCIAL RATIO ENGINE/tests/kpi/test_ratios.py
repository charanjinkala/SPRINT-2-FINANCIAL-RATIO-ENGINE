import pytest

from src.analytics.ratios import (
    net_profit_margin,
    operating_profit_margin,
    return_on_equity,
    return_on_capital_employed,
    return_on_assets,
)


# ----------------------------
# Net Profit Margin
# ----------------------------

def test_net_profit_margin_normal():
    assert net_profit_margin(145, 1653) == 8.77


def test_net_profit_margin_zero_sales():
    assert net_profit_margin(100, 0) is None


# ----------------------------
# Operating Profit Margin
# ----------------------------

def test_operating_profit_margin_normal():
    assert operating_profit_margin(202, 1653, 12.22) == (12.22, False)


def test_operating_profit_margin_mismatch():
    assert operating_profit_margin(202, 1653, 20.0) == (12.22, True)


# ----------------------------
# ROE
# ----------------------------

def test_return_on_equity_normal():
    assert return_on_equity(145, 21, 626) == 22.41


def test_return_on_equity_negative_equity():
    assert return_on_equity(100, 50, -100) is None


# ----------------------------
# ROCE
# ----------------------------

def test_return_on_capital_employed_normal():
    assert return_on_capital_employed(
        202,
        19,
        21,
        626,
        0
    ) == 28.28


# ----------------------------
# ROA
# ----------------------------

def test_return_on_assets_normal():
    assert return_on_assets(145, 907) == 15.99