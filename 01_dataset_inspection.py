# ==========================================
# RETAILIQ - DATASET INSPECTION
# ==========================================

import pandas as pd
from pathlib import Path

print("=" * 60)
print("       RETAILIQ - RETAIL SALES ANALYTICS")
print("=" * 60)

# Dataset path
BASE_DIR = Path(__file__).resolve().parent

file_path = BASE_DIR / "data" / "raw" / "Sample - Superstore.xls"

# Load dataset
print("\n[1] Loading Dataset...")

df = pd.read_excel(file_path, engine="xlrd")

print("Dataset loaded successfully!")

# Dataset dimensions
print("\n[2] Dataset Dimensions")

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# Column names
print("\n[3] Dataset Columns")

for column in df.columns:
    print("-", column)

# First five records
print("\n[4] First Five Records")

print(df.head())

# Dataset information
print("\n[5] Dataset Information")

df.info()

# Missing values
print("\n[6] Missing Values")

print(df.isnull().sum())

# Duplicate records
print("\n[7] Duplicate Records")

print("Total Duplicates:", df.duplicated().sum())

print("\n" + "=" * 60)
print("       DATASET INSPECTION COMPLETED")
print("=" * 60)