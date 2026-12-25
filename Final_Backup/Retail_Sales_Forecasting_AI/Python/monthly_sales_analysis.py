# ==========================================
# STEP 8: MONTHLY SALES TREND ANALYSIS
# ==========================================

import pandas as pd
from pathlib import Path

# ==========================================
# 1. LOAD DATASET
# ==========================================

project_path = Path(__file__).resolve().parent.parent

dataset_path = project_path / "Dataset" / "retail_sales_cleaned.csv"

df = pd.read_csv(dataset_path, encoding="utf-8-sig")

# ==========================================
# 2. CONVERT ORDER DATE
# ==========================================

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

# Remove rows with invalid dates
df = df.dropna(subset=["Order Date"])

# ==========================================
# 3. MONTHLY SALES AND PROFIT
# ==========================================

df["Year-Month"] = df["Order Date"].dt.to_period("M")

monthly_analysis = df.groupby("Year-Month").agg({
    "Sales": "sum",
    "Profit": "sum"
})

print("\n========== MONTHLY SALES AND PROFIT ==========")

print(monthly_analysis.round(2))

# ==========================================
# 4. HIGHEST SALES MONTH
# ==========================================

highest_sales_month = monthly_analysis["Sales"].idxmax()

print("\n========== HIGHEST SALES MONTH ==========")

print("Month:", highest_sales_month)

print(
    "Total Sales:",
    round(monthly_analysis["Sales"].max(), 2)
)

# ==========================================
# 5. LOWEST SALES MONTH
# ==========================================

lowest_sales_month = monthly_analysis["Sales"].idxmin()

print("\n========== LOWEST SALES MONTH ==========")

print("Month:", lowest_sales_month)

print(
    "Total Sales:",
    round(monthly_analysis["Sales"].min(), 2)
)

# ==========================================
# 6. YEARLY SALES ANALYSIS
# ==========================================

df["Year"] = df["Order Date"].dt.year

yearly_analysis = df.groupby("Year").agg({
    "Sales": "sum",
    "Profit": "sum"
})

print("\n========== YEARLY SALES AND PROFIT ==========")

print(yearly_analysis.round(2))

# ==========================================
# 7. SAVE MONTHLY ANALYSIS
# ==========================================

output_path = project_path / "Documentation" / "monthly_sales_analysis.csv"

monthly_analysis.to_csv(output_path, encoding="utf-8-sig")

print("\nMonthly Analysis CSV Saved Successfully!")

print("\n========== MONTHLY SALES ANALYSIS COMPLETED ==========")