# ==========================================
# STEP 6: ADVANCED BUSINESS ANALYSIS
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

print("\n========== DATASET LOADED SUCCESSFULLY ==========")

# ==========================================
# 3. TOP 10 PROFITABLE PRODUCTS
# ==========================================

product_profit = (
    df.groupby("Product Name")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== TOP 10 PROFITABLE PRODUCTS ==========")

print(product_profit.head(10))

# ==========================================
# 4. TOP 10 LOSS-MAKING PRODUCTS
# ==========================================

print("\n========== TOP 10 LOSS-MAKING PRODUCTS ==========")

print(product_profit.sort_values().head(10))

# ==========================================
# 5. CATEGORY WISE PROFIT ANALYSIS
# ==========================================

category_profit = (
    df.groupby("Category")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== CATEGORY WISE PROFIT ==========")

print(category_profit)

# ==========================================
# 6. SALES VS PROFIT ANALYSIS
# ==========================================

sales_profit = df.groupby("Category").agg({
    "Sales": "sum",
    "Profit": "sum"
})

print("\n========== CATEGORY SALES VS PROFIT ==========")

print(sales_profit.round(2))

# ==========================================
# 7. LOSS-MAKING PRODUCTS COUNT
# ==========================================

loss_products = product_profit[product_profit < 0]

print("\n========== LOSS-MAKING PRODUCTS SUMMARY ==========")

print("Total Loss-Making Products:", len(loss_products))

print("Total Loss:", round(loss_products.sum(), 2))

# ==========================================
# 8. FINAL RESULT
# ==========================================

print("\n========== BUSINESS ANALYSIS COMPLETED ==========")