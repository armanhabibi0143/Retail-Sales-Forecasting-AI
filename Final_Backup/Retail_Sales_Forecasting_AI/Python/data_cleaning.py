# =====================================================
# PROJECT: RETAIL SALES FORECASTING & CUSTOMER SEGMENTATION
# STEP 3: DATA CLEANING USING PANDAS
# =====================================================


# 1. Import Libraries

import pandas as pd
import numpy as np

from pathlib import Path


# 2. Define Dataset Path

project_folder = Path(__file__).resolve().parent.parent

input_file = project_folder / "Dataset" / "retail_sales.csv"

output_file = project_folder / "Dataset" / "retail_sales_cleaned.csv"


# 3. Load Dataset

df = pd.read_csv(
    input_file,
    encoding="latin1",
    sep=None,
    engine="python"
)

print("\n========== ORIGINAL DATASET ==========")

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])


# 4. Check Column Names

print("\n========== COLUMN NAMES ==========")

print(df.columns.tolist())


# 5. Check Missing Values

print("\n========== MISSING VALUES BEFORE CLEANING ==========")

print(df.isnull().sum())


# 6. Check Duplicate Records

print("\n========== DUPLICATE RECORDS ==========")

print("Total Duplicates:", df.duplicated().sum())


# 7. Remove Exact Duplicate Records

df = df.drop_duplicates()


# 8. Convert Date Columns

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    errors="coerce"
)


# 9. Convert Numeric Columns

numeric_columns = [
    "Sales",
    "Quantity",
    "Discount",
    "Profit"
]

for column in numeric_columns:

    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )


# 10. Check Missing Values Again

print("\n========== MISSING VALUES AFTER CLEANING ==========")

print(df.isnull().sum())


# 11. Check Data Types

print("\n========== DATA TYPES ==========")

print(df.dtypes)


# 12. Check Final Dataset

print("\n========== CLEANED DATASET ==========")

print(df.head())


# 13. Final Dataset Shape

print("\n========== FINAL DATASET SHAPE ==========")

print("Total Rows:", df.shape[0])

print("Total Columns:", df.shape[1])


# 14. Save Cleaned Dataset

df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

print("\n========== DATA CLEANING COMPLETED ==========")

print("Cleaned Dataset Saved Successfully!")

print("File Location:", output_file)


# =====================================================
# END OF STEP 3
# =====================================================