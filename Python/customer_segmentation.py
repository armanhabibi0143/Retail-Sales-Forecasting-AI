# ==========================================
# STEP 15: CUSTOMER SEGMENTATION
# K-MEANS CLUSTERING
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# ==========================================
# 1. PROJECT PATH
# ==========================================

project_path = Path(__file__).resolve().parent.parent

dataset_path = (
    project_path / "Dataset" / "retail_sales_cleaned.csv"
)

# ==========================================
# 2. LOAD DATASET
# ==========================================

df = pd.read_csv(dataset_path, encoding="utf-8-sig")

print("\nDataset Loaded Successfully!")

# ==========================================
# 3. CUSTOMER LEVEL DATA
# ==========================================

customer_data = df.groupby("Customer ID").agg({

    "Sales": "sum",

    "Profit": "sum",

    "Order ID": "nunique",

    "Order Date": "max"

}).reset_index()

# ==========================================
# 4. RENAME COLUMNS
# ==========================================

customer_data.rename(columns={

    "Sales": "Total Sales",

    "Profit": "Total Profit",

    "Order ID": "Total Orders",

    "Order Date": "Last Order Date"

}, inplace=True)

# ==========================================
# 5. CALCULATE RECENCY
# ==========================================

customer_data["Last Order Date"] = pd.to_datetime(
    customer_data["Last Order Date"],
    errors="coerce"
)

reference_date = pd.to_datetime(df["Order Date"]).max()

customer_data["Recency"] = (
    reference_date - customer_data["Last Order Date"]
).dt.days

# ==========================================
# 6. SELECT FEATURES
# ==========================================

features = [

    "Total Sales",

    "Total Profit",

    "Total Orders",

    "Recency"

]

X = customer_data[features]

# ==========================================
# 7. HANDLE MISSING VALUES
# ==========================================

X = X.fillna(X.median())

# ==========================================
# 8. FEATURE SCALING
# ==========================================

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

# ==========================================
# 9. APPLY K-MEANS
# ==========================================

kmeans = KMeans(

    n_clusters=3,

    random_state=42,

    n_init=10

)

customer_data["Cluster"] = kmeans.fit_predict(X_scaled)

# ==========================================
# 10. DISPLAY RESULTS
# ==========================================

print("\n========== CUSTOMER SEGMENTATION ==========")

print(
    customer_data.groupby("Cluster")[features].mean().round(2)
)

print("\nTotal Customers:", len(customer_data))

print("\nCluster Distribution:")

print(customer_data["Cluster"].value_counts().sort_index())

# ==========================================
# 11. SAVE CUSTOMER SEGMENTS
# ==========================================

output_path = (

    project_path / "Machine-Learning" / "customer_segments.csv"

)

customer_data.to_csv(

    output_path,

    index=False,

    encoding="utf-8-sig"

)

print("\nCustomer Segmentation Saved Successfully!")

print("\n========== STEP 15 COMPLETED ==========")