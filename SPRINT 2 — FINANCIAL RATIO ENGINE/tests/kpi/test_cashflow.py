from src.analytics.cashflow_kpis import (
    free_cash_flow,
    cfo_pat_ratio,
    cfo_quality_label,
    capex_intensity,
    fcf_conversion_rate,
    capital_allocation_pattern,
)


# -----------------------------
# Free Cash Flow
# -----------------------------

def test_free_cash_flow():
    assert free_cash_flow(11615, -6038) == 5577


# -----------------------------
# CFO / PAT Ratio
# -----------------------------

def test_cfo_pat_ratio():
    assert cfo_pat_ratio(11615, 14076) == 0.83


def test_cfo_pat_ratio_zero():
    assert cfo_pat_ratio(1000, 0) is None


# -----------------------------
# CFO Quality Label
# -----------------------------

def test_cfo_quality_high():
    assert cfo_quality_label(1.2) == "High Quality"


def test_cfo_quality_moderate():
    assert cfo_quality_label(0.75) == "Moderate"


def test_cfo_quality_low():
    assert cfo_quality_label(0.25) == "Accrual Risk"


# -----------------------------
# CapEx Intensity
# -----------------------------

def test_capex_intensity():
    assert capex_intensity(-6038, 50000) == (12.08, "Capital Intensive")


# -----------------------------
# FCF Conversion
# -----------------------------

def test_fcf_conversion():
    assert fcf_conversion_rate(5577, 15000) == 37.18


def test_fcf_conversion_zero():
    assert fcf_conversion_rate(5577, 0) is None


# -----------------------------
# Capital Allocation Pattern
# -----------------------------

def test_capital_allocation_pattern():
    assert capital_allocation_pattern(
        100,
        -50,
        -30
    ) == "Reinvestor"