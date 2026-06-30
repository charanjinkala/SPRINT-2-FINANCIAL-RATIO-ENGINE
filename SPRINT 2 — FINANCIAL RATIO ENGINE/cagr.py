"""
Financial Ratio Engine
Sprint 2 - Day 10

CAGR Engine
"""

from typing import Optional


def calculate_cagr(
    start_value: float,
    end_value: float,
    years: int
) -> tuple[Optional[float], Optional[str]]:

    if years <= 0:
        return None, "INVALID_YEARS"

    if start_value == 0:
        return None, "ZERO_BASE"

    if start_value > 0 and end_value < 0:
        return None, "DECLINE_TO_LOSS"

    if start_value < 0 and end_value > 0:
        return None, "TURNAROUND"

    if start_value < 0 and end_value < 0:
        return None, "BOTH_NEGATIVE"

    cagr = (((end_value / start_value) ** (1 / years)) - 1) * 100

    return round(cagr, 2), None


import pandas as pd


def _prepare_company_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Prepare company historical data for CAGR calculation.

    - Remove TTM rows
    - Extract year number
    - Sort by year
    """

    data = df.copy()

    data = data[data["year"] != "TTM"]

    data["year_num"] = (
        data["year"]
        .str.extract(r'(\d{4})')
        .astype(int)
    )

    data = data.sort_values("year_num")

    return data

def _calculate_metric_cagr(
    df: pd.DataFrame,
    column_name: str,
    years: int
) -> tuple[Optional[float], str]:
    """
    Generic CAGR calculator for Revenue, PAT and EPS.

    Parameters
    ----------
    df : pd.DataFrame
        Company historical data.

    column_name : str
        sales / net_profit / eps

    years : int
        3, 5 or 10

    Returns
    -------
    (cagr_value, flag)
    """

    data = _prepare_company_data(df)

    if len(data) < years + 1:
        return None, "INSUFFICIENT"

    start_value = data.iloc[-(years + 1)][column_name]
    end_value = data.iloc[-1][column_name]

    value, flag = calculate_cagr(
        start_value,
        end_value,
        years
    )

    if flag is not None:
        return None, flag

    return value, "OK"

def revenue_cagr(
    df: pd.DataFrame,
    years: int
):
    """
    Revenue CAGR
    """
    return _calculate_metric_cagr(
        df,
        "sales",
        years
    )


def pat_cagr(
    df: pd.DataFrame,
    years: int
):
    """
    PAT CAGR
    """
    return _calculate_metric_cagr(
        df,
        "net_profit",
        years
    )


def eps_cagr(
    df: pd.DataFrame,
    years: int
):
    """
    EPS CAGR
    """
    return _calculate_metric_cagr(
        df,
        "eps",
        years
    )