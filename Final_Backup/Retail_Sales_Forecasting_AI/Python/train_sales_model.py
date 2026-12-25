# ==========================================
# STEP 12: RANDOM FOREST SALES FORECASTING
# ==========================================

import pandas as pd
import numpy as np

from pathlib import Path

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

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
# 4. TIME-BASED TRAIN TEST SPLIT
# ==========================================

# First 80% records for training
# Last 20% records for testing

split_index = int(len(df) * 0.8)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

print("\nTraining Records:", len(X_train))
print("Testing Records:", len(X_test))

# ==========================================
# 5. TRAIN RANDOM FOREST MODEL
# ==========================================

model = RandomForestRegressor(
    n_estimators=200,
    max_depth=5,
    random_state=42
)

model.fit(X_train, y_train)

print("\nModel Training Completed Successfully!")

# ==========================================
# 6. MAKE PREDICTIONS
# ==========================================

y_pred = model.predict(X_test)

# ==========================================
# 7. MODEL EVALUATION
# ==========================================

mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

rmse = np.sqrt(mse)

r2 = r2_score(y_test, y_pred)

print("\n========== MODEL EVALUATION ==========")

print("MAE:", round(mae, 2))

print("MSE:", round(mse, 2))

print("RMSE:", round(rmse, 2))

print("R2 Score:", round(r2, 4))

# ==========================================
# 8. ACTUAL VS PREDICTED
# ==========================================

results = pd.DataFrame({

    "Actual Sales": y_test.values,

    "Predicted Sales": y_pred

})

print("\n========== ACTUAL VS PREDICTED SALES ==========")

print(results.round(2))

# ==========================================
# 9. SAVE RESULTS
# ==========================================

output_path = (
    project_path / "Machine-Learning" / "sales_model_results.csv"
)

results.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print("\nModel Results Saved Successfully!")

print("\n========== STEP 12 COMPLETED ==========")