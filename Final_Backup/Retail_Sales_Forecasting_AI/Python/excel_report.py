# ==========================================
# STEP 18: EXCEL REPORT GENERATION
# ==========================================

import pandas as pd
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Excel output folder
OUTPUT_FOLDER = BASE_DIR / "Excel"
OUTPUT_FOLDER.mkdir(exist_ok=True)

# Input files
files = {
    "Sales Data": BASE_DIR / "Dataset" / "retail_sales_cleaned.csv",

    "Customer Analysis": BASE_DIR / "Documentation" / "customer_analysis.csv",

    "Monthly Sales": BASE_DIR / "Documentation" / "monthly_sales_analysis.csv",

    "Customer Segments": BASE_DIR / "Machine-Learning" / "customer_segments.csv",

    "Segment Summary": BASE_DIR / "Documentation" / "customer_segment_summary.csv",

    "Future Predictions": BASE_DIR / "Machine-Learning" / "future_sales_predictions.csv",

    "Model Results": BASE_DIR / "Machine-Learning" / "sales_model_results.csv"
}

# Create Excel workbook
excel_path = OUTPUT_FOLDER / "Retail_Sales_Analysis_Report.xlsx"

with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:

    for sheet_name, file_path in files.items():

        if file_path.exists():

            data = pd.read_csv(file_path)

            data.to_excel(
                writer,
                sheet_name=sheet_name,
                index=False
            )

            print(f"{sheet_name} Sheet Created Successfully!")

        else:

            print(f"File Not Found: {file_path}")

print("\nExcel Report Saved Successfully!")
print("\n========== STEP 18 COMPLETED ==========")