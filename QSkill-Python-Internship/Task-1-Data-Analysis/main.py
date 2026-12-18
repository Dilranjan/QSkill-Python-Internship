
# QSkill Python Internship - Task 1
# Sales Data Analysis using Pandas and Matplotlib

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "dataset" / "sales_data.csv"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)

# 1. Load CSV dataset
df = pd.read_csv(DATA_PATH)

print("=" * 55)
print("       QSKILL - SALES DATA ANALYSIS PROJECT")
print("=" * 55)

# 2. Display dataset information
print("\nFIRST FIVE RECORDS:")
print(df.head())

print("\nDATASET INFORMATION:")
print(df.info())

print("\nSTATISTICAL SUMMARY:")
print(df.describe())

# 3. Calculate average sales
average_sales = df["Sales"].mean()
average_profit = df["Profit"].mean()

print("\nAVERAGE SALES:", round(average_sales, 2))
print("AVERAGE PROFIT:", round(average_profit, 2))

# 4. Category-wise sales analysis
category_sales = df.groupby("Category")["Sales"].sum()

print("\nCATEGORY-WISE TOTAL SALES:")
print(category_sales)

# 5. Bar Chart
plt.figure(figsize=(9, 5))
category_sales.plot(kind="bar")

plt.title("Total Sales by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "bar_chart.png")
plt.show()

# 6. Scatter Plot
plt.figure(figsize=(9, 5))
sns.scatterplot(
    data=df,
    x="Sales",
    y="Profit",
    hue="Category",
    s=100
)

plt.title("Sales vs Profit Analysis")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "scatter_plot.png")
plt.show()

# 7. Correlation Heatmap
numeric_data = df.select_dtypes(include="number")
correlation = numeric_data.corr()

plt.figure(figsize=(9, 6))
sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Sales Dataset Correlation Heatmap")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "heatmap.png")
plt.show()

# 8. Generate insights
best_category = category_sales.idxmax()
best_product = df.loc[df["Sales"].idxmax(), "Product"]
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

insights = f"""
QSKILL PYTHON INTERNSHIP
SALES DATA ANALYSIS REPORT

1. Total number of orders: {len(df)}

2. Total sales: Rs. {total_sales:,.2f}

3. Total profit: Rs. {total_profit:,.2f}

4. Average sales per order: Rs. {average_sales:,.2f}

5. Average profit per order: Rs. {average_profit:,.2f}

6. Best performing category: {best_category}

7. Highest selling product: {best_product}

OBSERVATIONS:

- The {best_category} category has the highest total sales.
- The product {best_product} has the highest individual sales.
- Sales and profit generally show a positive relationship.
- The correlation heatmap helps identify relationships
  between numerical variables.
- These findings can help businesses understand sales
  performance and improve decisions.
"""

print("\n", insights)

# 9. Save report
report_path = OUTPUT_DIR / "analysis_report.txt"
report_path.write_text(insights, encoding="utf-8")

print("\nAnalysis completed successfully!")
print("Charts and report saved in the output folder.")
