"""
Financial Ratio Engine
Sprint 2 - Day 13

Generate:
1. capital_allocation.csv
2. ratio_edge_cases.log
"""

import os
import sys
import sqlite3
import pandas as pd

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from src.analytics.cashflow_kpis import (
    capital_allocation_pattern
)

DB_PATH = "db/nifty100.db"

OUTPUT_DIR = "output"

os.makedirs(
    OUTPUT_DIR,
    exist_ok=True
)

DB_PATH = "db/nifty100.db"

OUTPUT_DIR = "output"

os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_tables():

    conn = sqlite3.connect(DB_PATH)

    financial_df = pd.read_sql(
        "SELECT * FROM financial_ratios",
        conn
    )

    cashflow_df = pd.read_sql(
        "SELECT * FROM cashflow",
        conn
    )

    companies_df = pd.read_sql(
        "SELECT * FROM companies",
        conn
    )

    sectors_df = pd.read_sql(
        "SELECT * FROM sectors",
        conn
    )

    conn.close()

    return (
        financial_df,
        cashflow_df,
        companies_df,
        sectors_df
    )
def generate_capital_allocation(
    cashflow_df
):
    """
    Generate capital allocation labels
    for every company-year.
    """

    rows = []

    for _, row in cashflow_df.iterrows():

        pattern = capital_allocation_pattern(
            row["operating_activity"],
            row["investing_activity"],
            row["financing_activity"]
        )

        rows.append({

            "company_id": row["company_id"],

            "year": row["year"],

            "capital_allocation_pattern": pattern

        })

    output_df = pd.DataFrame(rows)

    output_path = os.path.join(
        OUTPUT_DIR,
        "capital_allocation.csv"
    )

    output_df.to_csv(
        output_path,
        index=False
    )

    print(
        "capital_allocation.csv created."
    )

    return output_df
def generate_edge_case_log(
    financial_df,
    companies_df,
    sectors_df
):
    """
    Generate ratio_edge_cases.log
    """

    log_path = os.path.join(
        OUTPUT_DIR,
        "ratio_edge_cases.log"
    )

    merged = financial_df.merge(
        companies_df[
            [
                "id",
                "roce_percentage",
                "roe_percentage"
            ]
        ],
        left_on="company_id",
        right_on="id",
        how="left"
    )

    merged = merged.merge(
        sectors_df[
            [
                "company_id",
                "broad_sector"
            ]
        ],
        on="company_id",
        how="left"
    )

    with open(log_path, "w") as f:

        f.write("Ratio Edge Case Report\n")
        f.write("=" * 60 + "\n\n")

        for _, row in merged.iterrows():

            # Financial sector carve-out
            if row["broad_sector"] == "Financials":
                f.write(
                    f"{row['company_id']} {row['year']} : "
                    "Financial sector - leverage warning suppressed\n"
                )

            # ROE comparison
            if (
                pd.notna(row["return_on_equity_pct"])
                and pd.notna(row["roe_percentage"])
            ):

                diff = abs(
                    row["return_on_equity_pct"]
                    - row["roe_percentage"]
                )

                if diff > 5:

                    f.write(
                        f"{row['company_id']} {row['year']} : "
                        f"ROE mismatch ({diff:.2f}%)\n"
                    )

    print(
        "ratio_edge_cases.log created."
    )
def main():

    print("Loading tables...")

    (
        financial_df,
        cashflow_df,
        companies_df,
        sectors_df
    ) = load_tables()

    print("Financial Ratio Rows :", len(financial_df))
    print("Cashflow Rows        :", len(cashflow_df))
    print("Companies            :", len(companies_df))
    print("Sectors              :", len(sectors_df))
    print()

    generate_capital_allocation(
        cashflow_df
    )

    generate_edge_case_log(
        financial_df,
        companies_df,
        sectors_df
    )

    print()
    print("=" * 60)
    print("Day 13 Outputs Generated Successfully")
    print("Files created:")
    print("1. output/capital_allocation.csv")
    print("2. output/ratio_edge_cases.log")
    print("=" * 60)


if __name__ == "__main__":
    main()