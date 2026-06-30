"""
Financial Ratio Engine
Sprint 2 - Day 12

Populate financial_ratios table.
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

from src.analytics.ratios import (
    net_profit_margin,
    operating_profit_margin,
    return_on_equity,
    debt_to_equity,
    interest_coverage_ratio,
    asset_turnover,
)

from src.analytics.cashflow_kpis import (
    free_cash_flow,
    capex_intensity,
)

DB_PATH = "db/nifty100.db"


def load_tables():

    conn = sqlite3.connect(DB_PATH)

    profit_df = pd.read_sql(
        "SELECT * FROM profitandloss",
        conn
    )

    balance_df = pd.read_sql(
        "SELECT * FROM balancesheet",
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

    conn.close()

    profit_df = profit_df.drop_duplicates(
        subset=["company_id", "year"]
    )

    balance_df = balance_df.drop_duplicates(
        subset=["company_id", "year"]
    )

    cashflow_df = cashflow_df.drop_duplicates(
        subset=["company_id", "year"]
    )

    return (
        profit_df,
        balance_df,
        cashflow_df,
        companies_df
    )


def merge_tables(
    profit_df,
    balance_df,
    cashflow_df,
    companies_df
):
    """
    Merge all required tables.
    """

    merged = profit_df.merge(
        balance_df,
        on=["company_id", "year"],
        how="left",
        suffixes=("_profit", "_balance")
    )

    merged = merged.merge(
        cashflow_df,
        on=["company_id", "year"],
        how="left",
        suffixes=("", "_cash")
    )

    companies_df = companies_df.rename(
        columns={
            "id": "company_id"
        }
    )

    merged = merged.merge(
        companies_df[
            [
                "company_id",
                "book_value"
            ]
        ],
        on="company_id",
        how="left"
    )

    return merged


def calculate_kpis(df):

    rows = []

    for _, row in df.iterrows():

        opm, _ = operating_profit_margin(

            row["operating_profit"],
            row["sales"],
            row["opm_percentage"]

        )

        roe = return_on_equity(

            row["net_profit"],
            row["equity_capital"],
            row["reserves"]

        )

        de = debt_to_equity(

            row["borrowings"],
            row["equity_capital"],
            row["reserves"]

        )

        icr = interest_coverage_ratio(

            row["operating_profit"],
            row["other_income"],
            row["interest"]

        )

        at = asset_turnover(

            row["sales"],
            row["total_assets"]

        )

        fcf = free_cash_flow(

            row["operating_activity"],
            row["investing_activity"]

        )

        capex_result = capex_intensity(

            row["investing_activity"],
            row["sales"]

        )
        if capex_result is None:
            capex = None
        else:
            capex, _ = capex_result

        npm = net_profit_margin(

            row["net_profit"],
            row["sales"]

        )

        rows.append({

            "company_id": row["company_id"],
            "year": row["year"],

            "net_profit_margin_pct": npm,

            "operating_profit_margin_pct": opm,

            "return_on_equity_pct": roe,

            "debt_to_equity": de,

            "interest_coverage": icr,

            "asset_turnover": at,

            "free_cash_flow_cr": fcf,

            "capex_cr": capex,

            "earnings_per_share": row["eps"],

            "book_value_per_share": row["book_value"],

            "dividend_payout_ratio_pct": row["dividend_payout"],

            "total_debt_cr": row["borrowings"],

            "cash_from_operations_cr": row["operating_activity"]

        })

    return pd.DataFrame(rows)


def write_to_database(df):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("DELETE FROM financial_ratios")

    conn.commit()

    insert_sql = """
    INSERT INTO financial_ratios (

        company_id,
        year,

        net_profit_margin_pct,
        operating_profit_margin_pct,
        return_on_equity_pct,

        debt_to_equity,
        interest_coverage,
        asset_turnover,

        free_cash_flow_cr,
        capex_cr,

        earnings_per_share,
        book_value_per_share,

        dividend_payout_ratio_pct,

        total_debt_cr,

        cash_from_operations_cr

    )

    VALUES (

        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?

    )
    """

    for _, row in df.iterrows():

        cursor.execute(

            insert_sql,

            (

                row["company_id"],
                row["year"],

                row["net_profit_margin_pct"],
                row["operating_profit_margin_pct"],
                row["return_on_equity_pct"],

                row["debt_to_equity"],
                row["interest_coverage"],
                row["asset_turnover"],

                row["free_cash_flow_cr"],
                row["capex_cr"],

                row["earnings_per_share"],
                row["book_value_per_share"],

                row["dividend_payout_ratio_pct"],

                row["total_debt_cr"],

                row["cash_from_operations_cr"]

            )

        )

    conn.commit()

    count = cursor.execute(

        "SELECT COUNT(*) FROM financial_ratios"

    ).fetchone()[0]

    conn.close()

    print()
    print("=" * 60)
    print("financial_ratios populated successfully")
    print("Rows inserted :", count)
    print("=" * 60)


def main():

    print("Loading tables...")

    (

        profit_df,
        balance_df,
        cashflow_df,
        companies_df

    ) = load_tables()

    print("Profit Rows :", len(profit_df))
    print("Balance Rows:", len(balance_df))
    print("Cashflow Rows:", len(cashflow_df))

    print()

    merged_df = merge_tables(

        profit_df,
        balance_df,
        cashflow_df,
        companies_df

    )

    print("Merged Rows :", len(merged_df))

    print()

    ratio_df = calculate_kpis(

        merged_df

    )

    print("Calculated KPI Rows :", len(ratio_df))

    write_to_database(

        ratio_df

    )


if __name__ == "__main__":

    main()