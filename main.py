import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create charts folder if it does not exist
os.makedirs("charts", exist_ok=True)

# Set chart style
sns.set_theme(style="whitegrid")

# Load dataset
df = pd.read_csv("data/sales_data.csv")

# Convert Date column to datetime format
df["Date"] = pd.to_datetime(df["Date"])

# Sort data by date
df = df.sort_values("Date")

# Create Month column for monthly aggregation
df["Month"] = df["Date"].dt.to_period("M").astype(str)

# -------------------------------
# 1. Sales Over Time - Line Chart
# -------------------------------
daily_sales = df.groupby("Date")["Sales"].sum().reset_index()

plt.figure(figsize=(10, 5))
sns.lineplot(data=daily_sales, x="Date", y="Sales", marker="o", color="#2563eb")
plt.title("Sales Over Time")
plt.xlabel("Date")
plt.ylabel("Sales Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/sales_over_time.png", dpi=300)
plt.close()

# -------------------------------
# 2. Monthly Sales - Bar Chart
# -------------------------------
monthly_sales = df.groupby("Month")["Sales"].sum().reset_index()

plt.figure(figsize=(10, 5))
sns.barplot(data=monthly_sales, x="Month", y="Sales", color="#16a34a")
plt.title("Monthly Sales Aggregation")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/monthly_sales.png", dpi=300)
plt.close()

# -------------------------------
# 3. Category Sales - Bar Chart
# -------------------------------
category_sales = df.groupby("Category")["Sales"].sum().reset_index()
category_sales = category_sales.sort_values("Sales", ascending=False)

plt.figure(figsize=(8, 5))
sns.barplot(data=category_sales, x="Category", y="Sales", palette="viridis")
plt.title("Sales by Category")
plt.xlabel("Product Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("charts/category_sales.png", dpi=300)
plt.close()

# -------------------------------
# 4. Category Share - Pie Chart
# -------------------------------
plt.figure(figsize=(7, 7))
plt.pie(
    category_sales["Sales"],
    labels=category_sales["Category"],
    autopct="%1.1f%%",
    startangle=140
)
plt.title("Category-wise Sales Share")
plt.tight_layout()
plt.savefig("charts/category_share.png", dpi=300)
plt.close()

# -------------------------------
# 5. Region Sales - Bar Chart
# -------------------------------
region_sales = df.groupby("Region")["Sales"].sum().reset_index()
region_sales = region_sales.sort_values("Sales", ascending=False)

plt.figure(figsize=(8, 5))
sns.barplot(data=region_sales, x="Region", y="Sales", palette="mako")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("charts/region_sales.png", dpi=300)
plt.close()

# -------------------------------
# Generate Summary Report
# -------------------------------
total_sales = df["Sales"].sum()
best_category = category_sales.iloc[0]["Category"]
best_category_sales = category_sales.iloc[0]["Sales"]
best_month = monthly_sales.sort_values("Sales", ascending=False).iloc[0]["Month"]
best_month_sales = monthly_sales.sort_values("Sales", ascending=False).iloc[0]["Sales"]
best_region = region_sales.iloc[0]["Region"]

summary = f"""
Sales Data Visualization Summary

Total Sales:
{total_sales}

Best Performing Category:
{best_category} with total sales of {best_category_sales}

Best Performing Month:
{best_month} with total sales of {best_month_sales}

Best Performing Region:
{best_region}

Chart Interpretation:
The line chart shows the trend of sales over time and helps identify growth patterns across months.
The monthly bar chart makes it easy to compare total sales between months.
The category bar chart shows which product categories contribute the most to total sales.
The pie chart shows the percentage share of each category in total sales.
The region bar chart compares sales performance across different regions.

Chart Choices:
Line charts are useful for time series trends because they show movement over time.
Bar charts are useful for comparing categories, months, and regions clearly.
Pie charts are useful for showing proportional share among categories.

Formatting Notes:
Charts include clear titles, axis labels, readable legends, and rotated date labels where needed.
All charts are exported as PNG files in the charts folder.
"""

with open("summary.txt", "w", encoding="utf-8") as file:
    file.write(summary)

print("Analysis completed successfully.")
print("Charts saved in the charts folder.")
print("Summary saved as summary.txt.")
