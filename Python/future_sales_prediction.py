# ==========================================
# STEP 14: FUTURE SALES PREDICTION
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import joblib

from pathlib import Path

from sklearn.ensemble import RandomForestRegressor

# ==========================================
# 1. PROJECT PATH
# ==========================================

project_path = Path(__file__).resolve().parent.parent

dataset_path = (
    project_path / "Machine-Learning" / "monthly_sales_ml.csv"
)

# ==========================================
# 2. LOAD DATASET
# ==========================================

df = pd.read_csv(dataset_path, encoding="utf-8-sig")

print("\nDataset Loaded Successfully!")

# ==========================================
# 3. SELECT FEATURES
# ==========================================

features = [
    "Year",
    "Month",
    "Quarter",
    "Time_Index"
]

X = df[features]

y = df["Sales"]

# ==========================================
# 4. TRAIN MODEL ON FULL DATA
# ==========================================

model = RandomForestRegressor(
    n_estimators=200,
    max_depth=5,
    random_state=42
)

model.fit(X, y)

print("\nFinal Model Training Completed!")

# ==========================================
# 5. CREATE FUTURE 12 MONTHS DATA
# ==========================================

last_date = pd.to_datetime(df["Order Date"]).max()

future_dates = pd.date_range(
    start=last_date + pd.offsets.MonthBegin(1),
    periods=12,
    freq="MS"
)

future_data = pd.DataFrame({

    "Year": future_dates.year,

    "Month": future_dates.month,

    "Quarter": future_dates.quarter,

    "Time_Index": range(
        len(df),
        len(df) + 12
    )

})

# ==========================================
# 6. PREDICT FUTURE SALES
# ==========================================

future_predictions = model.predict(future_data)

future_data["Predicted Sales"] = future_predictions

future_data["Order Date"] = future_dates

print("\n========== FUTURE SALES PREDICTION ==========")

print(
    future_data[
        ["Order Date", "Predicted Sales"]
    ].round(2)
)

# ==========================================
# 7. SAVE PREDICTIONS
# ==========================================

output_path = (
    project_path / "Machine-Learning" / "future_sales_predictions.csv"
)

future_data.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print("\nFuture Predictions Saved Successfully!")

# ==========================================
# 8. SAVE TRAINED MODEL
# ==========================================

model_path = (
    project_path / "Machine-Learning" / "sales_forecasting_model.pkl"
)

joblib.dump(model, model_path)

print("\nTrained Model Saved Successfully!")

# ==========================================
# 9. CREATE FUTURE SALES CHART
# ==========================================

plt.figure(figsize=(12, 6))

plt.plot(
    future_data["Order Date"],
    future_data["Predicted Sales"],
    marker="o",
    linewidth=2
)

plt.title("Future Sales Forecast - Next 12 Months")

plt.xlabel("Month")

plt.ylabel("Predicted Sales")

plt.xticks(rotation=45)

plt.grid(True)

plt.tight_layout()

# ==========================================
# 10. SAVE CHART
# ==========================================

output_folder = (
    project_path / "Documentation" / "EDA_Charts"
)

output_folder.mkdir(parents=True, exist_ok=True)

plt.savefig(
    output_folder / "future_sales_forecast.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nFuture Sales Chart Saved Successfully!")

print("\n========== STEP 14 COMPLETED ==========")