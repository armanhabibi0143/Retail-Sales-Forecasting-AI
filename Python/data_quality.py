# =====================================================
# PROJECT: RETAIL SALES FORECASTING & CUSTOMER SEGMENTATION
# STEP 4: DATA QUALITY ANALYSIS
# =====================================================


# 1. Import Libraries

import pandas as pd
import numpy as np

from pathlib import Path


# 2. Load Cleaned Dataset

project_folder = Path(__file__).resolve().parent.parent

file_path = project_folder / "Dataset" / "retail_sales_cleaned.csv"

df = pd.read_csv(file_path, encoding="utf-8-sig")


# 3. Dataset Overview

print("\n========== DATASET OVERVIEW ==========")

print("Total Rows:", df.shape[0])

print("Total Columns:", df.shape[1])


# 4. Missing Values Analysis

print("\n========== MISSING VALUES ==========")

missing_values = df.isnull().sum()

print(missing_values)


# 5. Missing Values Percentage

print("\n========== MISSING VALUES PERCENTAGE ==========")

missing_percentage = (df.isnull().sum() / len(df)) * 100

print(missing_percentage.round(2))


# 6. Duplicate Records Check

print("\n========== DUPLICATE RECORDS ==========")

print("Duplicates:", df.duplicated().sum())


# 7. Data Types Check

print("\n========== DATA TYPES ==========")

print(df.dtypes)


# 8. Numeric Data Analysis

print("\n========== NUMERIC DATA SUMMARY ==========")

print(df.describe())


# 9. Check Negative Sales

print("\n========== NEGATIVE SALES ==========")

print("Negative Sales:", (df["Sales"] < 0).sum())


# 10. Check Negative Quantity

print("\n========== NEGATIVE QUANTITY ==========")

print("Negative Quantity:", (df["Quantity"] < 0).sum())


# 11. Check Negative Profit

print("\n========== NEGATIVE PROFIT ==========")

print("Negative Profit:", (df["Profit"] < 0).sum())


# 12. Check Unique Customers

print("\n========== UNIQUE CUSTOMERS ==========")

print("Total Customers:", df["Customer ID"].nunique())


# 13. Check Unique Orders

print("\n========== UNIQUE ORDERS ==========")

print("Total Orders:", df["Order ID"].nunique())


# 14. Final Data Quality Report

print("\n========== DATA QUALITY ANALYSIS COMPLETED ==========")