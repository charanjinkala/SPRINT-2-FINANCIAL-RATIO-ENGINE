"""
Financial Ratio Engine
Sprint 2 - Day 11

Cash Flow KPI Functions
"""

from typing import Optional


def free_cash_flow(
    operating_activity: float,
    investing_activity: float
) -> float:
    """
    Free Cash Flow

    Formula:
        CFO + Investing Activity
    """

    return round(
        operating_activity + investing_activity,
        2
    )


def cfo_pat_ratio(
    operating_activity: float,
    net_profit: float
) -> Optional[float]:
    """
    CFO / PAT Ratio
    """

    if net_profit == 0:
        return None

    return round(
        operating_activity / net_profit,
        2
    )


def cfo_quality_label(
    ratio: Optional[float]
) -> Optional[str]:

    if ratio is None:
        return None

    if ratio > 1:
        return "High Quality"

    if ratio >= 0.5:
        return "Moderate"

    return "Accrual Risk"


def capex_intensity(
    investing_activity: float,
    sales: float
):

    if sales == 0:
        return None

    value = abs(investing_activity) / sales * 100

    if value < 3:
        label = "Asset Light"

    elif value <= 8:
        label = "Moderate"

    else:
        label = "Capital Intensive"

    return round(value, 2), label


def fcf_conversion_rate(
    free_cash_flow_value: float,
    operating_profit: float
):

    if operating_profit == 0:
        return None

    return round(
        (free_cash_flow_value / operating_profit) * 100,
        2
    )


def capital_allocation_pattern(
    operating_activity: float,
    investing_activity: float,
    financing_activity: float
):

    signs = (
        operating_activity > 0,
        investing_activity > 0,
        financing_activity > 0
    )

    mapping = {

        (True, False, False):
            "Reinvestor",

        (True, True, False):
            "Liquidating Assets",

        (False, True, True):
            "Distress Signal",

        (False, False, True):
            "Growth Funded by Debt",

        (True, True, True):
            "Cash Accumulator",

        (False, False, False):
            "Pre-Revenue",

        (True, False, True):
            "Mixed"

    }

    return mapping.get(
        signs,
        "Unknown"
    )