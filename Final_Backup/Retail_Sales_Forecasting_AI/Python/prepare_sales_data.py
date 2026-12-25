# ==========================================
# STEP 11: PREPARE SALES DATA FOR ML
# ==========================================

import pandas as pd
from pathlib import Path

# ==========================================
# 1. PROJECT PATH
# ==========================================

project_path = Path(__file__).resolve().parent.parent

dataset_path = project_path / "Dataset" / "retail_sales_cleaned.csv"

# ==========================================
# 2. LOAD DATASET
# ==========================================

df = pd.read_csv(dataset_path, encoding="utf-8-sig")

print("\nDataset Loaded Successfully!")

# ==========================================
# 3. CONVERT ORDER DATE
# ==========================================

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

df = df.dropna(subset=["Order Date"])

# ==========================================
# 4. MONTHLY SALES AGGREGATION
# ==========================================

df["Year-Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Year-Month").agg({
    "Sales": "sum",
    "Profit": "sum"
}).reset_index()

# Convert Period into Timestamp
monthly_sales["Order Date"] = monthly_sales["Year-Month"].dt.to_timestamp()

monthly_sales.drop(columns=["Year-Month"], inplace=True)

# ==========================================
# 5. CREATE ML FEATURES
# ==========================================

monthly_sales["Year"] = monthly_sales["Order Date"].dt.year

monthly_sales["Month"] = monthly_sales["Order Date"].dt.month

monthly_sales["Quarter"] = monthly_sales["Order Date"].dt.quarter

monthly_sales["Time_Index"] = range(len(monthly_sales))

# ==========================================
# 6. DISPLAY DATA
# ==========================================

print("\n========== MONTHLY SALES DATA ==========")

print(monthly_sales.head(10))

print("\nTotal Monthly Records:", len(monthly_sales))

# ==========================================
# 7. SAVE ML DATASET
# ==========================================

output_path = project_path / "Machine-Learning" / "monthly_sales_ml.csv"

output_path.parent.mkdir(parents=True, exist_ok=True)

monthly_sales.to_csv(output_path, index=False, encoding="utf-8-sig")

print("\nMachine Learning Dataset Saved Successfully!")

print("\n========== STEP 11 COMPLETED ==========")