# ==========================================
# RETAILIQ - EXPORT CLEAN DATA FOR POWER BI
# ==========================================

import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "data" / "raw" / "Sample - Superstore.xls"
out_path = BASE_DIR / "data" / "processed" / "retailiq_clean.csv"

print("=" * 60)
print("       RETAILIQ - EXPORT FOR POWER BI")
print("=" * 60)

# 1. Load raw data
df = pd.read_excel(file_path, engine="xlrd")
print("\n[1] Raw data loaded:", df.shape[0], "rows")

# 2. Clean column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace("/", "_", regex=False)
    .str.replace("-", "_", regex=False)
    .str.replace(" ", "_", regex=False)
)

# 3. Time columns
df["year"] = df["order_date"].dt.year
df["month_num"] = df["order_date"].dt.month
df["month_name"] = df["order_date"].dt.strftime("%b")
df["year_month"] = df["order_date"].dt.strftime("%Y-%m")
df["quarter"] = "Q" + df["order_date"].dt.quarter.astype(str)

# 4. Business columns
df["profit_margin_pct"] = (df["profit"] / df["sales"] * 100).round(2)
df["discount_band"] = pd.cut(
    df["discount"],
    bins=[-0.01, 0, 0.2, 0.4, 1.0],
    labels=["0% (No discount)", "1-20%", "21-40%", "Above 40%"],
).astype(str)
df["is_loss"] = (df["profit"] < 0).astype(int)
print("[2] New columns added")

# 5. Save CSV
df.to_csv(out_path, index=False, encoding="utf-8-sig", date_format="%Y-%m-%d")
print("[3] CSV saved")

# 6. Verify
check = pd.read_csv(out_path)
print("\nRows:", check.shape[0])
print("Columns:", check.shape[1])
print("Total Sales:", round(check["sales"].sum(), 2))
print("Total Profit:", round(check["profit"].sum(), 2))
print("\nDiscount bands:")
print(check["discount_band"].value_counts())

print("\nFile saved at:", out_path)
print("=" * 60)
print("       EXPORT COMPLETED")
print("=" * 60)