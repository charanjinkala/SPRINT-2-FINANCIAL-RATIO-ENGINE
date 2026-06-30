"""
Financial Ratio Engine
Sprint 2 - Day 08

Contains profitability ratio calculations.

Author: Charan
"""

from typing import Optional

def net_profit_margin(
    net_profit: float,
    sales: float
) -> Optional[float]:
    """
    Calculate Net Profit Margin.

    Formula:
        (Net Profit / Sales) × 100

    Parameters
    ----------
    net_profit : float
        Profit After Tax (PAT)

    sales : float
        Total Sales / Revenue

    Returns
    -------
    float
        Net Profit Margin rounded to 2 decimals.

    None
        If sales is zero.
    """

    if sales == 0:
        return None

    return round((net_profit / sales) * 100, 2)


def operating_profit_margin(
    operating_profit: float,
    sales: float,
    source_opm: float
) -> tuple[Optional[float], bool]:
    """
    Calculate Operating Profit Margin (OPM).

    Formula:
        (Operating Profit / Sales) × 100

    Parameters
    ----------
    operating_profit : float
        Operating Profit

    sales : float
        Total Sales / Revenue

    source_opm : float
        Existing OPM value from the dataset for validation.

    Returns
    -------
    tuple
        (
            calculated_opm,
            mismatch_flag
        )

    calculated_opm : float | None
        Rounded to 2 decimals.
        Returns None if sales is zero.

    mismatch_flag : bool
        True if difference between calculated OPM
        and source OPM is greater than 1%.
    """

    if sales == 0:
        return None, False

    calculated_opm = round((operating_profit / sales) * 100, 2)

    mismatch_flag = abs(calculated_opm - source_opm) > 1

    return calculated_opm, mismatch_flag


def return_on_equity(
    net_profit: float,
    equity_capital: float,
    reserves: float
) -> Optional[float]:
    """
    Calculate Return on Equity (ROE).

    Formula:
        (Net Profit / (Equity Capital + Reserves)) × 100

    Parameters
    ----------
    net_profit : float
        Profit After Tax (PAT)

    equity_capital : float
        Paid-up equity capital

    reserves : float
        Reserves and surplus

    Returns
    -------
    float
        ROE rounded to 2 decimal places.

    None
        If total equity is less than or equal to zero.
    """

    total_equity = equity_capital + reserves

    if total_equity <= 0:
        return None

    return round((net_profit / total_equity) * 100, 2)

def return_on_capital_employed(
    operating_profit: float,
    depreciation: float,
    equity_capital: float,
    reserves: float,
    borrowings: float
) -> Optional[float]:
    """
    Calculate Return on Capital Employed (ROCE).

    Formula:
        EBIT = Operating Profit - Depreciation

        ROCE =
        (EBIT / (Equity Capital + Reserves + Borrowings)) × 100

    Parameters
    ----------
    operating_profit : float
        Operating Profit

    depreciation : float
        Depreciation Expense

    equity_capital : float
        Equity Capital

    reserves : float
        Reserves & Surplus

    borrowings : float
        Total Borrowings

    Returns
    -------
    float
        ROCE rounded to 2 decimal places.

    None
        If Capital Employed is less than or equal to zero.
    """

    ebit = operating_profit - depreciation

    capital_employed = (
        equity_capital
        + reserves
        + borrowings
    )

    if capital_employed <= 0:
        return None

    return round(
        (ebit / capital_employed) * 100,
        2
    )

def return_on_assets(
    net_profit: float,
    total_assets: float
) -> Optional[float]:
    """
    Calculate Return on Assets (ROA).

    Formula:
        (Net Profit / Total Assets) × 100

    Parameters
    ----------
    net_profit : float
        Profit After Tax (PAT)

    total_assets : float
        Total Assets

    Returns
    -------
    float
        ROA rounded to 2 decimal places.

    None
        If total_assets is less than or equal to zero.
    """

    if total_assets <= 0:
        return None

    return round(
        (net_profit / total_assets) * 100,
        2
    )

def debt_to_equity(
    borrowings: float,
    equity_capital: float,
    reserves: float
) -> Optional[float]:
    """
    Calculate Debt-to-Equity Ratio.

    Formula:
        Borrowings / (Equity Capital + Reserves)

    Parameters
    ----------
    borrowings : float
        Total Borrowings

    equity_capital : float
        Equity Capital

    reserves : float
        Reserves & Surplus

    Returns
    -------
    float
        Debt-to-Equity ratio rounded to 2 decimals.

    Returns 0
        If borrowings are zero (Debt-Free company).

    Returns None
        If total equity is less than or equal to zero.
    """

    if borrowings == 0:
        return 0

    total_equity = equity_capital + reserves

    if total_equity <= 0:
        return None

    return round(
        borrowings / total_equity,
        2
    )

def high_leverage_flag(
    debt_to_equity_ratio: Optional[float],
    broad_sector: str
) -> bool:
    """
    Determine whether a company has high leverage.

    Rule
    ----
    High Leverage = D/E > 5

    Exception
    ---------
    Companies in the Financials sector are excluded.

    Parameters
    ----------
    debt_to_equity_ratio : float | None

    broad_sector : str

    Returns
    -------
    bool
        True  -> High leverage

        False -> Otherwise
    """

    if debt_to_equity_ratio is None:
        return False

    if broad_sector == "Financials":
        return False

    return debt_to_equity_ratio > 5

def interest_coverage_ratio(
    operating_profit: float,
    other_income: float,
    interest: float
) -> Optional[float]:
    """
    Calculate Interest Coverage Ratio (ICR).

    Formula:
        (Operating Profit + Other Income) / Interest
    """

    if interest == 0:
        return None

    return round(
        (operating_profit + other_income) / interest,
        2
    )


def interest_coverage_label(
    interest: float
) -> Optional[str]:
    """
    Return display label for debt-free companies.
    """

    if interest == 0:
        return "Debt Free"

    return None

def interest_coverage_warning(
    interest_coverage: Optional[float]
) -> bool:
    """
    Check whether a company has a risky
    Interest Coverage Ratio (ICR).

    Rule
    ----
    ICR < 1.5
    """

    if interest_coverage is None:
        return False

    return interest_coverage < 1.5


def net_debt(
    borrowings: float,
    investments: float
) -> float:
    """
    Calculate Net Debt.

    Formula:
        Net Debt = Borrowings - Investments
    """

    return round(
        borrowings - investments,
        2
    )


def asset_turnover(
    sales: float,
    total_assets: float
) -> Optional[float]:
    """
    Calculate Asset Turnover Ratio.

    Formula:
        Sales / Total Assets
    """

    if total_assets <= 0:
        return None

    return round(
        sales / total_assets,
        2
    )