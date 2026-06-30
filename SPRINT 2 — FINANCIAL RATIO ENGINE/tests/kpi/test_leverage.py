from src.analytics.ratios import (
    debt_to_equity,
    high_leverage_flag,
    interest_coverage_ratio,
    interest_coverage_label,
    interest_coverage_warning,
    net_debt,
    asset_turnover,
)


# -----------------------------
# Debt to Equity
# -----------------------------

def test_debt_to_equity_debt_free():
    assert debt_to_equity(0, 100, 400) == 0


def test_debt_to_equity_normal():
    assert debt_to_equity(200, 100, 400) == 0.4


# -----------------------------
# High Leverage Flag
# -----------------------------

def test_high_leverage_flag():
    assert high_leverage_flag(6.2, "Industrials") is True


def test_high_leverage_financials():
    assert high_leverage_flag(6.2, "Financials") is False


# -----------------------------
# Interest Coverage Ratio
# -----------------------------

def test_interest_coverage_ratio():
    assert interest_coverage_ratio(202, 33, 19) == 12.37


def test_interest_coverage_zero_interest():
    assert interest_coverage_ratio(200, 50, 0) is None


# -----------------------------
# Debt Free Label
# -----------------------------

def test_interest_coverage_label():
    assert interest_coverage_label(0) == "Debt Free"


# -----------------------------
# ICR Warning
# -----------------------------

def test_interest_coverage_warning():
    assert interest_coverage_warning(1.2) is True


# -----------------------------
# Net Debt
# -----------------------------

def test_net_debt():
    assert net_debt(500, 100) == 400


# -----------------------------
# Asset Turnover
# -----------------------------

def test_asset_turnover():
    assert asset_turnover(1653, 907) == 1.82