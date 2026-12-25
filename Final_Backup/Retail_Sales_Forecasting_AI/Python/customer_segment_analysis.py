# ==========================================
# CUSTOMER SEGMENT BUSINESS ANALYSIS
# ==========================================

import pandas as pd
from pathlib import Path

# Project folder path
BASE_DIR = Path(__file__).resolve().parent.parent

# Read customer segmentation data
file_path = BASE_DIR / "Machine-Learning" / "customer_segments.csv"

df = pd.read_csv(file_path)

# ==========================================
# CLUSTER-WISE BUSINESS SUMMARY
# ==========================================

summary = df.groupby("Cluster").agg(
    Total_Customers=("Customer ID", "count"),
    Average_Sales=("Total Sales", "mean"),
    Average_Profit=("Total Profit", "mean"),
    Average_Orders=("Total Orders", "mean"),
    Average_Recency=("Recency", "mean")
).round(2)

print("\n========== CUSTOMER SEGMENT SUMMARY ==========")

print(summary)

# ==========================================
# SAVE SUMMARY
# ==========================================

output_path = BASE_DIR / "Documentation" / "customer_segment_summary.csv"

summary.to_csv(output_path)

print("\nCustomer Segment Analysis Saved Successfully!")

print("\n========== STEP 17 COMPLETED ==========")