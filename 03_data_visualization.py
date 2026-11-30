# ==========================================
# RETAILIQ - DATA VISUALIZATION
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "data" / "raw" / "Sample - Superstore.xls"
chart_dir = BASE_DIR / "reports" / "charts"
chart_dir.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_excel(file_path, engine="xlrd")

print("=" * 60)
print("       RETAILIQ - DATA VISUALIZATION")
print("=" * 60)

# 1. Monthly Revenue Trend
df["Year_Month"] = df["Order Date"].dt.to_period("M")
monthly_sales = df.groupby("Year_Month")["Sales"].sum()

plt.figure(figsize=(14, 6))
plt.plot(monthly_sales.index.astype(str), monthly_sales.values, marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=90)
plt.grid(True)
plt.tight_layout()
plt.savefig(chart_dir / "monthly_revenue.png")
plt.close()
print("Monthly Revenue Chart Created!")

# 2. Category-wise Revenue
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(9, 5))
category_sales.plot(kind="bar")
plt.title("Category-wise Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(chart_dir / "category_revenue.png")
plt.close()
print("Category Revenue Chart Created!")

# 3. Region-wise Profit
region_profit = df.groupby("Region")["Profit"].sum()

plt.figure(figsize=(9, 5))
region_profit.plot(kind="bar")
plt.title("Region-wise Profit")
plt.xlabel("Region")
plt.ylabel("Profit ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(chart_dir / "region_profit.png")
plt.close()
print("Region Profit Chart Created!")

# 4. Top 10 Products
top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 7))
top_products.sort_values().plot(kind="barh")
plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue ($)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(chart_dir / "top_products.png")
plt.close()
print("Top Products Chart Created!")

# 5. Discount vs Profit
discount_profit = df.groupby("Discount")["Profit"].sum()

plt.figure(figsize=(10, 6))
discount_profit.plot(kind="bar")
plt.title("Discount vs Profit Analysis")
plt.xlabel("Discount")
plt.ylabel("Total Profit ($)")
plt.xticks(rotation=45)
plt.axhline(y=0, color="black")
plt.tight_layout()
plt.savefig(chart_dir / "discount_profit.png")
plt.close()
print("Discount Profit Chart Created!")

print("\nAll charts successfully generated!")
print("Chart Location:", chart_dir)
print("=" * 60)
print("       RETAILIQ VISUALIZATION COMPLETED")
print("=" * 60)