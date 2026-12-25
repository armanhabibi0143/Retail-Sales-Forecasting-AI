# ==========================================
# STEP 10: MONTHLY SALES VISUALIZATION
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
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

df = df.dropna(subset=["Order Date"])

# ==========================================
# 3. MONTHLY SALES
# ==========================================

df["Year-Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Year-Month")["Sales"].sum()

# ==========================================
# 4. CREATE MONTHLY SALES CHART
# ==========================================

plt.figure(figsize=(15, 6))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o",
    linewidth=2
)

plt.title("Monthly Sales Trend (2014-2017)")

plt.xlabel("Month")

plt.ylabel("Total Sales")

plt.xticks(rotation=90)

plt.grid(True)

plt.tight_layout()

# ==========================================
# 5. SAVE CHART
# ==========================================

output_folder = project_path / "Documentation" / "EDA_Charts"

output_folder.mkdir(parents=True, exist_ok=True)

chart_path = output_folder / "monthly_sales_trend.png"

plt.savefig(chart_path, dpi=300, bbox_inches="tight")

plt.show()

print("\nMonthly Sales Chart Saved Successfully!")

print("\n========== STEP 10 COMPLETED ==========")