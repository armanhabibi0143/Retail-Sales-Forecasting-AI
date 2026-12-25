# ==========================================
# STEP 19: POWER BI DATA PREPARATION
# ==========================================

import pandas as pd
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Power BI folder
POWERBI_FOLDER = BASE_DIR / "PowerBI"
POWERBI_FOLDER.mkdir(exist_ok=True)

# Required datasets
files = {
    "Sales_Data.csv": BASE_DIR / "Dataset" / "retail_sales_cleaned.csv",

    "Monthly_Sales.csv": BASE_DIR / "Documentation" / "monthly_sales_analysis.csv",

    "Customer_Segments.csv": BASE_DIR / "Machine-Learning" / "customer_segments.csv",

    "Customer_Summary.csv": BASE_DIR / "Documentation" / "customer_segment_summary.csv",

    "Future_Sales_Predictions.csv": BASE_DIR / "Machine-Learning" / "future_sales_predictions.csv",

    "Model_Results.csv": BASE_DIR / "Machine-Learning" / "sales_model_results.csv"
}

# Copy datasets
for output_name, input_path in files.items():

    if input_path.exists():

        df = pd.read_csv(input_path)

        output_path = POWERBI_FOLDER / output_name

        df.to_csv(output_path, index=False, encoding="utf-8-sig")

        print(f"{output_name} Saved Successfully!")

    else:

        print(f"File Not Found: {input_path}")

print("\nPower BI Data Preparation Completed!")
print("\n========== STEP 19 COMPLETED ==========")