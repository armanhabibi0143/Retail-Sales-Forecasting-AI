# ==========================================
# STEP 7: CUSTOMER ANALYSIS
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
# 2. CUSTOMER WISE ANALYSIS
# ==========================================

customer_analysis = df.groupby("Customer Name").agg({

    "Order ID": "nunique",
    "Sales": "sum",
    "Profit": "sum"

})

customer_analysis.rename(columns={

    "Order ID": "Total Orders",
    "Sales": "Total Sales",
    "Profit": "Total Profit"

}, inplace=True)

# ==========================================
# 3. TOP 10 CUSTOMERS BY SALES
# ==========================================

print("\n========== TOP 10 CUSTOMERS BY SALES ==========")

print(
    customer_analysis
    .sort_values("Total Sales", ascending=False)
    .head(10)
    .round(2)
)

# ==========================================
# 4. TOP 10 CUSTOMERS BY PROFIT
# ==========================================

print("\n========== TOP 10 CUSTOMERS BY PROFIT ==========")

print(
    customer_analysis
    .sort_values("Total Profit", ascending=False)
    .head(10)
    .round(2)
)

# ==========================================
# 5. TOP 10 CUSTOMERS BY ORDERS
# ==========================================

print("\n========== TOP 10 CUSTOMERS BY ORDERS ==========")

print(
    customer_analysis
    .sort_values("Total Orders", ascending=False)
    .head(10)
)

# ==========================================
# 6. LOSS-MAKING CUSTOMERS
# ==========================================

loss_customers = customer_analysis[
    customer_analysis["Total Profit"] < 0
]

print("\n========== LOSS-MAKING CUSTOMERS ==========")

print(
    loss_customers
    .sort_values("Total Profit")
    .head(10)
    .round(2)
)

print("\nTotal Loss-Making Customers:", len(loss_customers))

# ==========================================
# 7. SAVE CUSTOMER ANALYSIS
# ==========================================

output_path = project_path / "Documentation" / "customer_analysis.csv"

customer_analysis.to_csv(output_path, encoding="utf-8-sig")

print("\nCustomer Analysis CSV Saved Successfully!")

print("\n========== CUSTOMER ANALYSIS COMPLETED ==========")