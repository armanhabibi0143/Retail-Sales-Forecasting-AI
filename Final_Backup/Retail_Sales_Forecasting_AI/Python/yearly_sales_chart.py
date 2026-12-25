# ==========================================
# STEP 9: YEARLY SALES VISUALIZATION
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
# 2. DATE CONVERSION
# ==========================================

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

df = df.dropna(subset=["Order Date"])

# ==========================================
# 3. YEARLY SALES
# ==========================================

df["Year"] = df["Order Date"].dt.year

yearly_sales = df.groupby("Year")["Sales"].sum()

# ==========================================
# 4. CREATE LINE CHART
# ==========================================

plt.figure(figsize=(10, 6))

plt.plot(
    yearly_sales.index,
    yearly_sales.values,
    marker="o",
    linewidth=2
)

plt.title("Yearly Sales Trend (2014-2017)")

plt.xlabel("Year")

plt.ylabel("Total Sales")

plt.xticks(yearly_sales.index)

plt.grid(True)

# ==========================================
# 5. SAVE CHART
# ==========================================

output_folder = project_path / "Documentation" / "EDA_Charts"

output_folder.mkdir(parents=True, exist_ok=True)

chart_path = output_folder / "yearly_sales_trend.png"

plt.savefig(chart_path, dpi=300, bbox_inches="tight")

plt.show()

print("\nYearly Sales Chart Saved Successfully!")

print("\n========== STEP 9 COMPLETED ==========")