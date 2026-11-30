# ==========================================
# RETAILIQ - CREATE SQL DATABASE
# ==========================================

import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "data" / "raw" / "Sample - Superstore.xls"
db_path = BASE_DIR / "data" / "processed" / "retailiq.db"

print("=" * 60)
print("       RETAILIQ - SQL DATABASE CREATION")
print("=" * 60)

# 1. Load raw data
df = pd.read_excel(file_path, engine="xlrd")
print("\n[1] Raw data loaded:", df.shape[0], "rows")

# 2. Clean column names (SQL friendly)
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace("/", "_", regex=False)
    .str.replace("-", "_", regex=False)
    .str.replace(" ", "_", regex=False)
)
print("[2] Column names cleaned")

# 3. Dates ko text format (YYYY-MM-DD) mein convert karo
df["order_date"] = df["order_date"].dt.strftime("%Y-%m-%d")
df["ship_date"] = df["ship_date"].dt.strftime("%Y-%m-%d")
print("[3] Dates converted")

# 4. SQLite database mein save karo
conn = sqlite3.connect(db_path)
df.to_sql("sales", conn, if_exists="replace", index=False)
print("[4] Table 'sales' created")

# 5. Verify
count = pd.read_sql("SELECT COUNT(*) AS total_rows FROM sales", conn)
print("\n[5] Rows in database table:")
print(count)

sample = pd.read_sql(
    "SELECT order_id, order_date, category, sales, profit FROM sales LIMIT 5",
    conn,
)
print("\nSample records:")
print(sample)

conn.close()

print("\nDatabase saved at:", db_path)
print("=" * 60)
print("       DATABASE CREATION COMPLETED")
print("=" * 60)