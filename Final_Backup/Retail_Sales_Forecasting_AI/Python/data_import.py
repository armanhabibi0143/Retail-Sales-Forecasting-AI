# ==================================================
# PROJECT: RETAIL SALES FORECASTING & CUSTOMER SEGMENTATION
# STEP 2: DATASET IMPORT
# ==================================================


# 1. Import Libraries

import pandas as pd
import numpy as np
from pathlib import Path


# 2. Define Dataset Path

project_folder = Path(__file__).resolve().parent.parent

file_path = project_folder / "Dataset" / "retail_sales.csv"


# 3. Load Dataset

# df = pd.read_csv(file_path)
# Load Dataset with Encoding Support

df = pd.read_csv(file_path, encoding="latin1")


# 4. Display First 5 Rows

print("\n========== FIRST 5 ROWS ==========")

print(df.head())


# 5. Display Last 5 Rows

print("\n========== LAST 5 ROWS ==========")

print(df.tail())


# 6. Check Dataset Shape

print("\n========== DATASET SHAPE ==========")

print("Total Rows:", df.shape[0])

print("Total Columns:", df.shape[1])


# 7. Display Column Names

print("\n========== COLUMN NAMES ==========")

print(df.columns.tolist())


# 8. Dataset Information

print("\n========== DATASET INFORMATION ==========")

df.info()


# 9. Check Missing Values

print("\n========== MISSING VALUES ==========")

print(df.isnull().sum())


# 10. Check Duplicate Records

print("\n========== DUPLICATE RECORDS ==========")

print(df.duplicated().sum())


# 11. Statistical Summary

print("\n========== STATISTICAL SUMMARY ==========")

print(df.describe())


# ==================================================
# END OF STEP 2
# ==================================================