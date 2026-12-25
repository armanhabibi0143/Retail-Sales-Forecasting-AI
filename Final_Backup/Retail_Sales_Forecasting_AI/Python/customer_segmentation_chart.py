# ==========================================
# CUSTOMER SEGMENTATION VISUALIZATION
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project folder path
BASE_DIR = Path(__file__).resolve().parent.parent

# Read customer segmentation data
file_path = BASE_DIR / "Machine-Learning" / "customer_segments.csv"

df = pd.read_csv(file_path)

# Create chart folder
chart_folder = BASE_DIR / "Documentation" / "EDA_Charts"
chart_folder.mkdir(parents=True, exist_ok=True)

# ==========================================
# CHART 1: CUSTOMER CLUSTER DISTRIBUTION
# ==========================================

cluster_counts = df["Cluster"].value_counts().sort_index()

plt.figure(figsize=(8, 5))

cluster_counts.plot(kind="bar")

plt.title("Customer Segmentation Distribution")
plt.xlabel("Customer Cluster")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(chart_folder / "customer_cluster_distribution.png")

plt.show()

# ==========================================
# CHART 2: CUSTOMER SALES VS PROFIT
# ==========================================

plt.figure(figsize=(9, 6))

for cluster in sorted(df["Cluster"].unique()):

    cluster_data = df[df["Cluster"] == cluster]

    plt.scatter(
        cluster_data["Total Sales"],
        cluster_data["Total Profit"],
        label=f"Cluster {cluster}",
        alpha=0.6
    )

plt.title("Customer Segmentation: Sales vs Profit")
plt.xlabel("Total Sales")
plt.ylabel("Total Profit")
plt.legend()

plt.tight_layout()

plt.savefig(chart_folder / "customer_sales_profit_clusters.png")

plt.show()

print("\nCustomer Segmentation Charts Saved Successfully!")
print("\n========== STEP 16 COMPLETED ==========")