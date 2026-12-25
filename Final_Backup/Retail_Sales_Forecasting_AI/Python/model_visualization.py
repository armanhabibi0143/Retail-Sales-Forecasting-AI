# ==========================================
# STEP 13: MODEL PERFORMANCE VISUALIZATION
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# 1. PROJECT PATH
# ==========================================

project_path = Path(__file__).resolve().parent.parent

dataset_path = (
    project_path / "Machine-Learning" / "monthly_sales_ml.csv"
)

results_path = (
    project_path / "Machine-Learning" / "sales_model_results.csv"
)

# ==========================================
# 2. LOAD DATA
# ==========================================

df = pd.read_csv(dataset_path, encoding="utf-8-sig")

results = pd.read_csv(results_path, encoding="utf-8-sig")

# ==========================================
# 3. GET TEST PERIOD DATES
# ==========================================

split_index = int(len(df) * 0.8)

test_dates = df["Order Date"].iloc[split_index:]

results["Order Date"] = test_dates.values

# ==========================================
# 4. CREATE LINE CHART
# ==========================================

plt.figure(figsize=(12, 6))

plt.plot(
    results["Order Date"],
    results["Actual Sales"],
    marker="o",
    label="Actual Sales"
)

plt.plot(
    results["Order Date"],
    results["Predicted Sales"],
    marker="o",
    label="Predicted Sales"
)

plt.title("Actual vs Predicted Sales")

plt.xlabel("Month")

plt.ylabel("Sales")

plt.xticks(rotation=45)

plt.legend()

plt.grid(True)

plt.tight_layout()

# ==========================================
# 5. SAVE CHART
# ==========================================

output_folder = (
    project_path / "Documentation" / "EDA_Charts"
)

output_folder.mkdir(parents=True, exist_ok=True)

chart_path = (
    output_folder / "actual_vs_predicted_sales.png"
)

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nModel Visualization Saved Successfully!")

print("\n========== STEP 13 COMPLETED ==========")