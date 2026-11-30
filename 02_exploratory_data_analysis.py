# ==========================================
# RETAILIQ - EXPLORATORY DATA ANALYSIS
# ==========================================

import pandas as pd
from pathlib import Path

print("=" * 65)
print("          RETAILIQ - BUSINESS DATA ANALYSIS")
print("=" * 65)

# Load Dataset
BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "data" / "raw" / "Sample - Superstore.xls"

df = pd.read_excel(file_path, engine="xlrd")

# ==========================================
# 1. BUSINESS PERFORMANCE
# ==========================================

print("\n[1] OVERALL BUSINESS PERFORMANCE")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
total_products = df["Product ID"].nunique()
total_quantity = df["Quantity"].sum()

average_order_value = total_sales / total_orders
profit_margin = (total_profit / total_sales) * 100

print(f"Total Revenue: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Total Customers: {total_customers:,}")
print(f"Unique Products: {total_products:,}")
print(f"Total Quantity Sold: {total_quantity:,}")
print(f"Average Order Value: ${average_order_value:,.2f}")
print(f"Profit Margin: {profit_margin:.2f}%")

# ==========================================
# 2. CATEGORY ANALYSIS
# ==========================================

print("\n[2] CATEGORY-WISE PERFORMANCE")

category_analysis = df.groupby("Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
).sort_values(by="Total_Sales", ascending=False)

print(category_analysis.round(2))

# ==========================================
# 3. REGIONAL ANALYSIS
# ==========================================

print("\n[3] REGION-WISE PERFORMANCE")

region_analysis = df.groupby("Region").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Orders=("Order ID", "nunique")
).sort_values(by="Total_Sales", ascending=False)

print(region_analysis.round(2))

# ==========================================
# 4. TOP 10 PRODUCTS
# ==========================================

print("\n[4] TOP 10 PRODUCTS BY REVENUE")

top_products = df.groupby("Product Name").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).sort_values(by="Total_Sales", ascending=False).head(10)

print(top_products.round(2))

# ==========================================
# 5. LOSS-MAKING PRODUCTS
# ==========================================

print("\n[5] LOSS-MAKING PRODUCTS")

product_profit = df.groupby("Product Name")["Profit"].sum()

loss_products = product_profit[product_profit < 0].sort_values()

print(loss_products.head(10).round(2))

# ==========================================
# 6. MONTHLY SALES ANALYSIS
# ==========================================

print("\n[6] MONTHLY SALES ANALYSIS")

df["Year_Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Year_Month").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
)

print(monthly_sales.round(2))

# ==========================================
# 7. CUSTOMER SEGMENT ANALYSIS
# ==========================================

print("\n[7] CUSTOMER SEGMENT ANALYSIS")

segment_analysis = df.groupby("Segment").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Orders=("Order ID", "nunique")
)

print(segment_analysis.round(2))

# ==========================================
# 8. DISCOUNT ANALYSIS
# ==========================================

print("\n[8] DISCOUNT ANALYSIS")

discount_analysis = df.groupby("Discount").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Orders=("Order ID", "nunique")
)

print(discount_analysis.round(2))

# ==========================================
# COMPLETED
# ==========================================

print("\n" + "=" * 65)
print("          RETAILIQ - EDA COMPLETED")
print("=" * 65)