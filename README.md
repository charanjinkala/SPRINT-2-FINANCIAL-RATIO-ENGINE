# Nifty100 Financial Intelligence Platform

A Python-based financial analytics platform that processes financial statements of Nifty100 companies, computes key financial ratios, generates investment insights, and stores results in SQLite.

---

# Project Overview

This project analyzes financial data for Nifty100 companies and computes various financial KPIs including profitability, leverage, efficiency, CAGR, and cash flow metrics.

The platform also generates analytical reports such as Capital Allocation patterns and Ratio Edge Case logs.

---

# Technologies Used

- Python 3
- Pandas
- SQLite3
- Jupyter Notebook
- PyTest

---

# Project Structure

```
Nifty100_Financial_Intelligence Platform/

│
├── data/
│
├── db/
│   └── nifty100.db
│
├── notebooks/
│   ├── Sprint2_Day08_Profitability.ipynb
│   ├── Sprint2_Day09_Leverage.ipynb
│   ├── Sprint2_Day10_CAGR.ipynb
│   ├── Sprint2_Day11_Cashflow.ipynb
│   ├── Sprint2_Day12_PopulateFinancialRatios.ipynb
│   ├── Sprint2_Day13_outputs.ipynb
│   └── Sprint2_Day14_Review.ipynb
│
├── output/
│   ├── capital_allocation.csv
│   ├── ratio_edge_cases.log
│   ├── load_audit.csv
│   └── validation_failures.csv
│
├── src/
│   ├── analytics/
│   │   ├── ratios.py
│   │   ├── cagr.py
│   │   ├── cashflow_kpis.py
│   │   ├── populate_financial_ratios.py
│   │   └── day13_outputs.py
│   │
│   └── etl/
│       ├── loader.py
│       ├── validator.py
│       └── normaliser.py
│
├── tests/
│   └── kpi/
│       ├── test_ratios.py
│       ├── test_leverage.py
│       ├── test_cagr.py
│       └── test_cashflow.py
│
└── README.md
```

---

# Sprint 2 Features

## Day 08 – Profitability Ratios

Implemented:

- Net Profit Margin
- Operating Profit Margin
- Return on Equity
- Return on Capital Employed
- Return on Assets

---

## Day 09 – Leverage & Efficiency

Implemented:

- Debt to Equity
- High Leverage Detection
- Interest Coverage Ratio
- Interest Coverage Warning
- Net Debt
- Asset Turnover

---

## Day 10 – CAGR Engine

Implemented:

- Revenue CAGR
- PAT CAGR
- EPS CAGR

Edge Cases:

- Invalid Years
- Zero Base
- Turnaround
- Decline to Loss
- Both Negative
- Insufficient History

---

## Day 11 – Cash Flow KPIs

Implemented:

- Free Cash Flow
- CFO/PAT Ratio
- CFO Quality Label
- CapEx Intensity
- FCF Conversion
- Capital Allocation Pattern

---

## Day 12 – Financial Ratio Population

- Loaded Profit & Loss, Balance Sheet, Cash Flow and Company data
- Removed duplicate company-year records
- Calculated KPIs
- Populated financial_ratios SQLite table

Rows Inserted:

1263

---

## Day 13 – Reports

Generated:

- output/capital_allocation.csv
- output/ratio_edge_cases.log

---

## Day 14 – Verification

Completed:

- All KPI tests passed
- financial_ratios verification
- Screener preview
- Sprint review notebook

---

# Database

SQLite Database:

```
db/nifty100.db
```

Main Tables:

- companies
- profitandloss
- balancesheet
- cashflow
- financial_ratios
- sectors

---

# Testing

Run all tests:

```bash
python -m pytest tests/kpi -v
```

Result:

```
38 Passed
0 Failed
```

---

# Output Files

```
output/

capital_allocation.csv

ratio_edge_cases.log
```

---

# Exit Criteria

Completed:

- financial_ratios table contains 1263 rows
- KPI calculations completed
- Reports generated successfully
- All unit tests passed
- Sprint review completed

---

# Future Scope

- Stock Screening Dashboard
- Peer Comparison
- Financial Trend Visualization
- Company Ranking Engine
- Portfolio Recommendation
- Machine Learning Based Quality Score

---

# Author

Charan

Financial Intelligence Platform

Sprint 2 Completed
