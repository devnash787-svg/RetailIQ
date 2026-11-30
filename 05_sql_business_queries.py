# ==========================================
# RETAILIQ - SQL BUSINESS QUERIES
# ==========================================

import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
db_path = BASE_DIR / "data" / "processed" / "retailiq.db"

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)

conn = sqlite3.connect(db_path)


def run_query(title, query):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)
    print(pd.read_sql(query, conn).to_string(index=False))


# Query 1: Overall KPIs
run_query(
    "[Q1] OVERALL KPIs",
    """
    SELECT
        ROUND(SUM(sales), 2)                      AS total_revenue,
        ROUND(SUM(profit), 2)                     AS total_profit,
        COUNT(DISTINCT order_id)                  AS total_orders,
        COUNT(DISTINCT customer_id)               AS total_customers,
        ROUND(SUM(profit) * 100.0 / SUM(sales), 2) AS profit_margin_pct
    FROM sales
    """,
)

# Query 2: Category-wise profit margin
run_query(
    "[Q2] CATEGORY-WISE PROFIT MARGIN",
    """
    SELECT
        category,
        ROUND(SUM(sales), 2)                       AS revenue,
        ROUND(SUM(profit), 2)                      AS profit,
        ROUND(SUM(profit) * 100.0 / SUM(sales), 2) AS margin_pct
    FROM sales
    GROUP BY category
    ORDER BY margin_pct DESC
    """,
)

# Query 3: Sub-categories sorted by profit (worst first)
run_query(
    "[Q3] SUB-CATEGORY PROFIT (WORST FIRST)",
    """
    SELECT
        sub_category,
        ROUND(SUM(sales), 2)                       AS revenue,
        ROUND(SUM(profit), 2)                      AS profit,
        ROUND(SUM(profit) * 100.0 / SUM(sales), 2) AS margin_pct
    FROM sales
    GROUP BY sub_category
    ORDER BY profit ASC
    """,
)

# Query 4: Discount band analysis
run_query(
    "[Q4] DISCOUNT BAND ANALYSIS",
    """
    SELECT
        CASE
            WHEN discount = 0    THEN '0% (No discount)'
            WHEN discount <= 0.2 THEN '1-20%'
            WHEN discount <= 0.4 THEN '21-40%'
            ELSE 'Above 40%'
        END AS discount_band,
        COUNT(*)                                   AS line_items,
        ROUND(SUM(sales), 2)                       AS revenue,
        ROUND(SUM(profit), 2)                      AS profit,
        ROUND(SUM(profit) * 100.0 / SUM(sales), 2) AS margin_pct
    FROM sales
    GROUP BY discount_band
    ORDER BY MIN(discount)
    """,
)

# Query 5: Yearly revenue and growth
run_query(
    "[Q5] YEARLY REVENUE AND GROWTH",
    """
    WITH yearly AS (
        SELECT
            substr(order_date, 1, 4) AS year,
            SUM(sales)               AS revenue,
            SUM(profit)              AS profit
        FROM sales
        GROUP BY year
    )
    SELECT
        year,
        ROUND(revenue, 2) AS revenue,
        ROUND(profit, 2)  AS profit,
        ROUND(
            (revenue - LAG(revenue) OVER (ORDER BY year)) * 100.0
            / LAG(revenue) OVER (ORDER BY year), 2
        ) AS growth_pct
    FROM yearly
    ORDER BY year
    """,
)

conn.close()

print("\n" + "=" * 70)
print("       SQL QUERIES COMPLETED")
print("=" * 70)