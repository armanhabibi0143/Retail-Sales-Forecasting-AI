# =====================================================
# PROJECT: RETAIL SALES FORECASTING & CUSTOMER SEGMENTATION
# STEP 5: EXPLORATORY DATA ANALYSIS (EDA)
# =====================================================


# 1. Import Libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path


# 2. Define Project Paths

project_folder = Path(__file__).resolve().parent.parent

file_path = project_folder / "Dataset" / "retail_sales_cleaned.csv"

output_folder = project_folder / "Documentation" / "EDA_Charts"

output_folder.mkdir(parents=True, exist_ok=True)


# 3. Load Dataset

df = pd.read_csv(file_path, encoding="utf-8-sig")

# Convert Date Columns

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    errors="coerce"
)


# 4. Basic Business Analysis

print("\n========== BUSINESS OVERVIEW ==========")

total_sales = df["Sales"].sum()

total_profit = df["Profit"].sum()

total_orders = df["Order ID"].nunique()

total_customers = df["Customer ID"].nunique()

total_quantity = df["Quantity"].sum()

average_order_value = total_sales / total_orders

print("Total Sales:", round(total_sales, 2))

print("Total Profit:", round(total_profit, 2))

print("Total Orders:", total_orders)

print("Total Customers:", total_customers)

print("Total Quantity Sold:", total_quantity)

print("Average Order Value:", round(average_order_value, 2))


# 5. Category Wise Sales Analysis

print("\n========== CATEGORY WISE SALES ==========")

category_sales = df.groupby("Category")["Sales"].sum()

print(category_sales.sort_values(ascending=False))


# 6. Region Wise Sales Analysis

print("\n========== REGION WISE SALES ==========")

region_sales = df.groupby("Region")["Sales"].sum()

print(region_sales.sort_values(ascending=False))


# 7. Top 10 Products Analysis

print("\n========== TOP 10 PRODUCTS ==========")

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products)


# 8. Customer Wise Sales Analysis

print("\n========== TOP 10 CUSTOMERS ==========")

top_customers = (
    df.groupby("Customer Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_customers)


# 9. Monthly Sales Analysis

print("\n========== MONTHLY SALES ==========")

monthly_sales = (
    df.set_index("Order Date")["Sales"]
    .resample("ME")
    .sum()
)

print(monthly_sales)


# 10. Category Wise Profit Analysis

print("\n========== CATEGORY WISE PROFIT ==========")

category_profit = df.groupby("Category")["Profit"].sum()

print(category_profit.sort_values(ascending=False))


# =====================================================
# VISUALIZATION
# =====================================================


# 11. Category Wise Sales Chart

plt.figure(figsize=(9, 5))

category_sales.sort_values().plot(
    kind="bar",
    title="Sales by Product Category"
)

plt.xlabel("Category")

plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(output_folder / "category_sales.png")

plt.show()


# 12. Region Wise Sales Chart

plt.figure(figsize=(9, 5))

region_sales.sort_values().plot(
    kind="bar",
    title="Sales by Region"
)

plt.xlabel("Region")

plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(output_folder / "region_sales.png")

plt.show()


# 13. Monthly Sales Trend Chart

plt.figure(figsize=(12, 5))

monthly_sales.plot(
    kind="line",
    marker="o",
    title="Monthly Sales Trend"
)

plt.xlabel("Month")

plt.ylabel("Total Sales")

plt.grid(True)

plt.tight_layout()

plt.savefig(output_folder / "monthly_sales.png")

plt.show()


# 14. Top 10 Products Chart

plt.figure(figsize=(12, 6))

top_products.sort_values().plot(
    kind="barh",
    title="Top 10 Products by Sales"
)

plt.xlabel("Total Sales")

plt.ylabel("Product Name")

plt.tight_layout()

plt.savefig(output_folder / "top_products.png")

plt.show()


# 15. Category Wise Profit Chart

plt.figure(figsize=(9, 5))

category_profit.sort_values().plot(
    kind="bar",
    title="Profit by Product Category"
)

plt.xlabel("Category")

plt.ylabel("Total Profit")

plt.tight_layout()

plt.savefig(output_folder / "category_profit.png")

plt.show()


# 16. Discount vs Profit Analysis

plt.figure(figsize=(9, 5))

sns.scatterplot(
    data=df,
    x="Discount",
    y="Profit",
    alpha=0.5
)

plt.title("Discount vs Profit Analysis")

plt.xlabel("Discount")

plt.ylabel("Profit")

plt.tight_layout()

plt.savefig(output_folder / "discount_profit.png")

plt.show()


# =====================================================
# END OF EDA
# =====================================================

print("\n========== EDA COMPLETED SUCCESSFULLY ==========")

print("All Charts Saved Successfully!")

print("Chart Location:", output_folder)






# Category Wise Profit Analysis

category_profit = df.groupby("Category")["Profit"].sum()

print("\n========== CATEGORY WISE PROFIT RANKING ==========")

print(category_profit.sort_values(ascending=False))


# Find Most Profitable Category

most_profitable_category = category_profit.idxmax()

print("\nMost Profitable Category:", most_profitable_category)

print("Highest Profit:", round(category_profit.max(), 2))