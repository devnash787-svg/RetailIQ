# ==========================================
# RETAILIQ - STREAMLIT DASHBOARD
# ==========================================

import pandas as pd
import plotly.express as px
import streamlit as st
from pathlib import Path

st.set_page_config(page_title="RetailIQ", page_icon="📊", layout="wide")

DATA_PATH = (
    Path(__file__).resolve().parent.parent / "data" / "processed" / "retailiq_clean.csv"
)


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH, parse_dates=["order_date", "ship_date"])


df = load_data()

st.title("📊 RetailIQ - Retail Sales Analytics")
st.caption("Sales, profit and discount insights from the Superstore dataset (2022-2025)")

# ---------- Sidebar filters ----------
st.sidebar.header("Filters")

years = sorted(int(y) for y in df["year"].unique())
sel_years = st.sidebar.multiselect("Year", years, default=years)

regions = sorted(df["region"].unique())
sel_regions = st.sidebar.multiselect("Region", regions, default=regions)

categories = sorted(df["category"].unique())
sel_categories = st.sidebar.multiselect("Category", categories, default=categories)

fdf = df[
    df["year"].isin(sel_years)
    & df["region"].isin(sel_regions)
    & df["category"].isin(sel_categories)
]

if fdf.empty:
    st.warning("No data for the selected filters. Please select at least one option in each filter.")
    st.stop()

# ---------- KPI cards ----------
revenue = fdf["sales"].sum()
profit = fdf["profit"].sum()
orders = fdf["order_id"].nunique()
customers = fdf["customer_id"].nunique()
margin = profit / revenue * 100

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Revenue", f"${revenue:,.0f}")
c2.metric("Profit", f"${profit:,.0f}")
c3.metric("Orders", f"{orders:,}")
c4.metric("Customers", f"{customers:,}")
c5.metric("Profit Margin", f"{margin:.2f}%")

st.divider()

COLOR_MAP = {"Profit": "#2ca02c", "Loss": "#d62728"}

# ---------- Monthly revenue ----------
st.subheader("Monthly Revenue Trend")
monthly = fdf.groupby("year_month", as_index=False)["sales"].sum()
fig = px.line(monthly, x="year_month", y="sales", markers=True,
              labels={"year_month": "Month", "sales": "Revenue ($)"})
fig.update_yaxes(rangemode="tozero")
st.plotly_chart(fig)

# ---------- Category and Discount ----------
col_a, col_b = st.columns(2)

with col_a:
    st.subheader("Category: Revenue vs Profit")
    cat = fdf.groupby("category", as_index=False)[["sales", "profit"]].sum()
    fig = px.bar(cat, x="category", y=["sales", "profit"], barmode="group",
                 labels={"value": "Amount ($)", "category": "Category", "variable": ""})
    st.plotly_chart(fig)

with col_b:
    st.subheader("Discount Band vs Profit")
    band_order = ["0% (No discount)", "1-20%", "21-40%", "Above 40%"]
    disc = fdf.groupby("discount_band", as_index=False)["profit"].sum()
    disc["Result"] = disc["profit"].apply(lambda v: "Profit" if v >= 0 else "Loss")
    fig = px.bar(disc, x="discount_band", y="profit", color="Result",
                 color_discrete_map=COLOR_MAP,
                 category_orders={"discount_band": band_order},
                 labels={"discount_band": "Discount band", "profit": "Profit ($)"})
    st.plotly_chart(fig)

# ---------- Sub-category and Region ----------
col_c, col_d = st.columns(2)

with col_c:
    st.subheader("Sub-Category Profit")
    sub = fdf.groupby("sub_category", as_index=False)["profit"].sum().sort_values("profit")
    sub["Result"] = sub["profit"].apply(lambda v: "Profit" if v >= 0 else "Loss")
    fig = px.bar(sub, x="profit", y="sub_category", orientation="h", color="Result",
                 color_discrete_map=COLOR_MAP, height=550,
                 labels={"profit": "Profit ($)", "sub_category": "Sub-Category"})
    st.plotly_chart(fig)

with col_d:
    st.subheader("Region-wise Profit")
    reg = fdf.groupby("region", as_index=False)["profit"].sum().sort_values("profit", ascending=False)
    fig = px.bar(reg, x="region", y="profit",
                 labels={"region": "Region", "profit": "Profit ($)"})
    st.plotly_chart(fig)

# ---------- Key findings ----------
st.divider()
st.subheader("Key Findings (full dataset)")
st.markdown(
    r"""
- **Furniture** earns \$754K revenue but only a **2.61% margin**, versus about 17% for Technology and Office Supplies.
- **Tables** (-\$17.8K) and **Bookcases** (-\$3.6K) are loss-making sub-categories.
- **Discounts above 20%** are linked with losses: lines with 21-40% discount lost \$36.0K and lines above 40% lost \$100.0K.
- Margin falls from **29.56%** with no discount to **-77.37%** above 40% discount.

*These are associations in the data. The dataset has no cost or shipping columns, so other factors cannot be fully ruled out.*
"""
)