# RetailIQ: Retail Sales Analytics

End-to-end retail analytics project: data cleaning and EDA in Python, business queries in SQL, an interactive Power BI dashboard, and a live Streamlit web app.

**Live app:** https://retailiq-hj6zydm6zedhknrdxjqwvw.streamlit.app/

## Overview

RetailIQ analyses the Superstore sales dataset (10,194 order lines, Jan 2022 to Dec 2025) to answer one business question: **where is the business making and losing profit?**

| KPI | Value |
|---|---|
| Revenue | $2,326,534 |
| Profit | $292,297 |
| Profit margin | 12.56% |
| Orders | 5,111 |
| Customers | 804 |

## Tech Stack

- **Python** (Pandas, Matplotlib, Plotly): cleaning, EDA, charts
- **SQL** (SQLite): business queries and root-cause analysis
- **Power BI**: 2-page dashboard
- **Streamlit**: live web app with filters
- **Git and GitHub**: version control

## Key Findings

1. **Furniture is the weak spot.** It earns $754K in revenue but only a 2.61% margin, versus 17.45% for Technology and 17.22% for Office Supplies.
2. **Tables, Bookcases and Supplies lose money.** Tables lose $17.8K, Bookcases $3.6K and Supplies $1.2K.
3. **Heavy discounts go with losses.** Margin is 29.56% with no discount, 11.86% at 1-20%, -15.29% at 21-40% and -77.37% above 40%. Order lines with more than 20% discount lost $136K in total.
4. **Tables are profitable without discounts.** Tables with 0% discount earned $13.3K profit, while Tables with more than 20% discount lost $30.8K.
5. **Growth.** Revenue fell 4.26% in 2023, then grew 29.80% in 2024 and 21.44% in 2025. Sales peak every September to December.
6. **West is the strongest region** by profit ($110.8K), and Central the weakest ($39.9K).

### Suggested actions

- Review or cap discounts above 20%, starting with Tables and Bookcases.
- Investigate pricing and costs in Furniture.
- Plan stock and promotions around the September to December peak.

> These are associations in the data, not proven causes. The dataset has no cost or shipping columns, so other factors cannot be fully ruled out.

## Screenshots

### Power BI: Overview
![Power BI Page 1](reports/screenshots/powerbi_page1.png)

### Power BI: Category, Sub-Category and Region
![Power BI Page 2](reports/screenshots/powerbi_page2.png)

### Streamlit App
![Streamlit App](reports/screenshots/streamlit_app.png)

## Project Structure

```
RetailIQ/
├── data/
│   ├── raw/                      # original Superstore file
│   └── processed/                # cleaned CSV for Power BI and Streamlit
├── powerbi/                      # Power BI dashboard (.pbix)
├── reports/
│   ├── charts/                   # Python charts
│   └── screenshots/              # dashboard screenshots
├── streamlit_app/app.py          # Streamlit web app
├── 01_dataset_inspection.py
├── 02_exploratory_data_analysis.py
├── 03_data_visualization.py
├── 04_create_database.py
├── 05_sql_business_queries.py
├── 06_sql_root_cause.py
├── 07_export_for_powerbi.py
└── requirements.txt
```

## How to Run

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run streamlit_app/app.py
```

To run the analysis scripts (01 to 07), also install `xlrd` and `matplotlib`:

```
pip install xlrd matplotlib
```

## Dataset

Sample Superstore dataset (Tableau sample data).