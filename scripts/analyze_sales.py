# Program 3: Retail Sales Analysis

import pandas as pd
from pathlib import Path

# Locate project folder
project_folder = Path(__file__).resolve().parents[1]

# Load cleaned dataset
file_path = project_folder / "data" / "processed" / "cleaned_sales.csv"

df = pd.read_csv(file_path, parse_dates=["Order Date"])

# 1. Overall Sales Performance
print("\n===== OVERALL SALES PERFORMANCE =====")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
average_sales = df["Sales"].mean()

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Average Sales:", round(average_sales, 2))

# 2. Sales by Category
print("\n===== SALES BY CATEGORY =====")

category_sales = df.groupby("Category")["Sales"].sum()
print(category_sales.sort_values(ascending=False))

# 3. Sales by Region
print("\n===== SALES BY REGION =====")

region_sales = df.groupby("Region")["Sales"].sum()
print(region_sales.sort_values(ascending=False))

# 4. Top 10 Best-Selling Products
print("\n===== TOP 10 PRODUCTS =====")

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products)

# 5. Monthly Sales Analysis
print("\n===== MONTHLY SALES =====")

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

print(monthly_sales)

# 6. Save analysis results
output_path = project_folder / "outputs" / "sales_analysis.txt"

with open(output_path, "w") as file:
    file.write("RETAIL SALES ANALYSIS REPORT\n\n")
    file.write(f"Total Sales: {total_sales:.2f}\n")
    file.write(f"Total Profit: {total_profit:.2f}\n")
    file.write(f"Total Orders: {total_orders}\n")
    file.write(f"Average Sales: {average_sales:.2f}\n\n")
    file.write("SALES BY CATEGORY\n")
    file.write(category_sales.to_string())
    file.write("\n\nSALES BY REGION\n")
    file.write(region_sales.to_string())
    file.write("\n\nTOP 10 PRODUCTS\n")
    file.write(top_products.to_string())
    file.write("\n\nMONTHLY SALES\n")
    file.write(monthly_sales.to_string())

print("\nSales analysis completed successfully!")
print("Report saved in outputs folder.")