\# Retail Sales Forecasting \& Customer Segmentation Using AI



An end-to-end Data Analytics and Machine Learning project that analyzes retail sales data, identifies customer segments, and generates future sales forecasts using Python and Power BI.



\## Project Overview



The objective of this project is to analyze retail sales data and generate meaningful business insights using Data Analytics, Machine Learning, and Data Visualization techniques.



The project uses the Sample Superstore dataset to understand sales performance, profitability, customer purchasing behavior, and future sales trends.



\## Project Objectives



\- Analyze historical retail sales data.

\- Perform data cleaning and preprocessing.

\- Explore sales, profit, category, and regional performance.

\- Identify customer segments using K-Means clustering.

\- Build a sales forecasting model using Random Forest Regressor.

\- Create an interactive Power BI dashboard.

\- Generate Excel reports for business analysis.



\## Technology Stack



| Technology | Purpose |

|---|---|

| Python | Programming |

| Pandas | Data Cleaning and Analysis |

| NumPy | Numerical Operations |

| Matplotlib | Data Visualization |

| Seaborn | Statistical Visualization |

| Scikit-learn | Machine Learning |

| Jupyter Notebook | Data Analysis |

| Excel | Reporting |

| Power BI | Interactive Dashboard |

| VS Code | Development Environment |

| Git \& GitHub | Version Control |



\## Dataset Information



\*\*Dataset:\*\* Sample Superstore



\- Total Records: 9,994

\- Total Columns: 21

\- Data Type: Retail Sales Data



The dataset contains information about orders, customers, products, sales, profit, discounts, categories, and regions.



\## Project Features



\### 1. Data Cleaning

\- Handled missing values.

\- Checked duplicate records.

\- Prepared cleaned datasets.

\- Performed data quality checks.



\### 2. Exploratory Data Analysis (EDA)

\- Monthly sales analysis.

\- Yearly sales analysis.

\- Category-wise sales and profit.

\- Region-wise sales performance.

\- Top-selling products.

\- Discount and profit analysis.



\### 3. Customer Segmentation



Applied K-Means clustering to group customers based on their sales and profit-related behavior.



\*\*Customer Segmentation Results:\*\*



| Cluster | Customers |

|---|---:|

| Cluster 0 | 171 |

| Cluster 1 | 108 |

| Cluster 2 | 514 |

| \*\*Total\*\* | \*\*793\*\* |



Note: Cluster numbers are algorithm-generated labels and do not automatically represent high-, medium-, or low-value customers.



\### 4. Sales Forecasting



Developed a Random Forest Regressor model for experimental future sales forecasting.



\- Historical observations: 48 months.

\- Model Features: Year, Month, Quarter, Time Index.

\- Forecast Period: January 2018 to December 2018.

\- Total Predictions: 12 months.



The forecast is exploratory and should not be treated as a production-grade prediction. Verified model accuracy metrics are not currently available.



\### 5. Excel Reporting



Generated an Excel report containing seven sheets:



1\. Sales Data

2\. Customer Analysis

3\. Monthly Sales

4\. Customer Segments

5\. Segment Summary

6\. Future Predictions

7\. Model Results



\### 6. Power BI Dashboard



Created an interactive Retail Sales Analytics Dashboard.



\*\*Dashboard Highlights:\*\*

\- Total Sales

\- Total Profit

\- Total Orders

\- Total Customers

\- Average Discount

\- Monthly Sales Trend

\- Category-wise Sales

\- Regional Profit

\- Top 10 Products

\- Customer Segmentation

\- Future Sales Forecast

\- Interactive Slicers and Reset Filters



\## Key Business Insights



\- Technology was the most profitable product category.

\- 2017 recorded the highest yearly sales and profit in the analyzed dataset.

\- 155 customers had negative aggregated profit.

\- 793 customers were grouped into three clusters.



\## Project Folder Structure



```text

Retail-Sales-Forecasting-AI/

│

├── Dataset/

│

├── Documentation/

│   ├── EDA\_Charts/

│   └── Project Reports

│

├── Excel/

│   └── Retail\_Sales\_Analysis\_Report.xlsx

│

├── Machine-Learning/

│   ├── customer\_segments.csv

│   ├── future\_sales\_predictions.csv

│   ├── monthly\_sales\_ml.csv

│   ├── sales\_forecasting\_model.pkl

│   └── sales\_model\_results.csv

│

├── Notebooks/

│

├── PowerBI/

│   ├── Retail\_Sales\_Analytics\_Dashboard.pbix

│   └── Retail\_Sales\_Analytics\_Dashboard.pdf

│

├── Project\_Screenshots/

│   └── PowerBI\_Dashboard.png

│

├── Python/

│   └── Python Scripts

│

├── .gitignore

├── README.md

└── requirements.txt

```



\## Installation and Setup



\### Step 1: Clone the Repository



```bash

git clone https://github.com/mohdaman0143/Retail-Sales-Forecasting-AI.git

```



\### Step 2: Open Project Folder



```bash

cd Retail-Sales-Forecasting-AI

```



\### Step 3: Create Virtual Environment



```bash

python -m venv .venv

```



\### Step 4: Activate Virtual Environment (Windows)



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



\### Step 5: Install Required Libraries



```bash

pip install -r requirements.txt

```



\### Step 6: Open Project



Open the project folder in Visual Studio Code and explore the Python scripts, datasets, notebooks, and Power BI dashboard.



\## Project Files



\- \*\*Power BI Dashboard:\*\* `PowerBI/Retail\_Sales\_Analytics\_Dashboard.pbix`

\- \*\*Dashboard PDF:\*\* `PowerBI/Retail\_Sales\_Analytics\_Dashboard.pdf`

\- \*\*Excel Report:\*\* `Excel/Retail\_Sales\_Analysis\_Report.xlsx`

\- \*\*Machine Learning Model:\*\* `Machine-Learning/sales\_forecasting\_model.pkl`

\- \*\*Customer Segments:\*\* `Machine-Learning/customer\_segments.csv`



\## Future Improvements



\- Improve forecasting performance using additional historical data.

\- Evaluate models using MAE, RMSE, and other suitable metrics.

\- Compare multiple forecasting algorithms.

\- Develop a web-based analytics application.

\- Add automated data updates and reporting.

## Dashboard Preview

![Power BI Dashboard](Project_Screenshots/PowerBI_Dashboard.png)


\## Author



\*\*Mohd Arman Habibi\*\*



MCA Student  

Teerthanker Mahaveer University (TMU), Moradabad



\*\*Project:\*\* Retail Sales Forecasting \& Customer Segmentation Using AI



\## GitHub Repository



https://github.com/armanhabibi0143/Retail-Sales-Forecasting-AI



\---



\*This project was developed as part of an MCA academic internship project.\*

