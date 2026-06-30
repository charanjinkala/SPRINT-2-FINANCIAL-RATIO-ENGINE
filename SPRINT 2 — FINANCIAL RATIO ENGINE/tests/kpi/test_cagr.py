from src.analytics.cagr import calculate_cagr


# ---------------------------------
# Normal CAGR
# ---------------------------------

def test_cagr_normal():
    assert calculate_cagr(100, 150, 5) == (8.45, None)


# ---------------------------------
# Same Value
# ---------------------------------

def test_cagr_same_value():
    assert calculate_cagr(100, 100, 5) == (0.0, None)


# ---------------------------------
# Zero Base
# ---------------------------------

def test_zero_base():
    assert calculate_cagr(0, 200, 5) == (None, "ZERO_BASE")


# ---------------------------------
# Decline to Loss
# ---------------------------------

def test_decline_to_loss():
    assert calculate_cagr(100, -20, 5) == (None, "DECLINE_TO_LOSS")


# ---------------------------------
# Turnaround
# ---------------------------------

def test_turnaround():
    assert calculate_cagr(-100, 200, 5) == (None, "TURNAROUND")


# ---------------------------------
# Both Negative
# ---------------------------------

def test_both_negative():
    assert calculate_cagr(-100, -50, 5) == (None, "BOTH_NEGATIVE")


# ---------------------------------
# Invalid Years
# ---------------------------------

def test_invalid_years():
    assert calculate_cagr(100, 200, 0) == (None, "INVALID_YEARS")


# ---------------------------------
# 3 Year CAGR
# ---------------------------------

def test_three_year_cagr():
    value, flag = calculate_cagr(100, 150, 3)
    assert round(value, 2) == 14.47
    assert flag is None


# ---------------------------------
# 10 Year CAGR
# ---------------------------------

def test_ten_year_cagr():
    value, flag = calculate_cagr(100, 300, 10)
    assert round(value, 2) == 11.61
    assert flag is None


# ---------------------------------
# Large Numbers
# ---------------------------------

def test_large_numbers():
    value, flag = calculate_cagr(1000, 5000, 5)
    assert round(value, 2) == 37.97
    assert flag is None


    