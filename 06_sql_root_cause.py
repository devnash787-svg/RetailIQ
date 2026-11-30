# ==========================================
# RETAILIQ - SQL ROOT CAUSE ANALYSIS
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


# Query 6: Furniture sub-categories - kitna discount diya ja raha hai?
run_query(
    "[Q6] FURNITURE: DISCOUNT BEHAVIOUR BY SUB-CATEGORY",
    """
    SELECT
        sub_category,
        COUNT(*)                                          AS line_items,
        ROUND(AVG(discount) * 100, 1)                     AS avg_discount_pct,
        ROUND(SUM(CASE WHEN discount > 0.3 THEN 1 ELSE 0 END)
              * 100.0 / COUNT(*), 1)                      AS pct_items_above_30,
        ROUND(SUM(profit), 2)                             AS profit
    FROM sales
    WHERE category = 'Furniture'
    GROUP BY sub_category
    ORDER BY profit ASC
    """,
)

# Query 7: Tables - discount band ke hisaab se profit
run_query(
    "[Q7] TABLES: PROFIT BY DISCOUNT BAND",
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
        ROUND(SUM(profit), 2)                      AS profit
    FROM sales
    WHERE sub_category = 'Tables'
    GROUP BY discount_band
    ORDER BY MIN(discount)
    """,
)

conn.close()

print("\n" + "=" * 70)
print("       ROOT CAUSE QUERIES COMPLETED")
print("=" * 70)