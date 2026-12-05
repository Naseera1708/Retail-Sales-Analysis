# Program 4: Retail Sales Data Visualization

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Locate project folder
project_folder = Path(__file__).resolve().parents[1]

# Load cleaned dataset
file_path = project_folder / "data" / "processed" / "cleaned_sales.csv"

df = pd.read_csv(file_path, parse_dates=["Order Date"])

# Create output folder
output_folder = project_folder / "outputs" / "figures"
output_folder.mkdir(parents=True, exist_ok=True)

# Set visualization style
sns.set_theme(style="whitegrid")

# Create dashboard
fig, axes = plt.subplots(2, 2, figsize=(18, 12))

# 1. Category-wise Sales
category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)

sns.barplot(
    x=category_sales.index,
    y=category_sales.values,
    ax=axes[0, 0]
)

axes[0, 0].set_title("Sales by Category")
axes[0, 0].set_xlabel("Category")
axes[0, 0].set_ylabel("Total Sales")

# 2. Region-wise Sales
region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

sns.barplot(
    x=region_sales.index,
    y=region_sales.values,
    ax=axes[0, 1]
)

axes[0, 1].set_title("Sales by Region")
axes[0, 1].set_xlabel("Region")
axes[0, 1].set_ylabel("Total Sales")

# 3. Monthly Sales Trend
df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

axes[1, 0].plot(
    range(len(monthly_sales)),
    monthly_sales.values,
    marker="o"
)

axes[1, 0].set_xticks(range(0, len(monthly_sales), 3))
axes[1, 0].set_xticklabels(
    monthly_sales.index.astype(str)[::3],
    rotation=45,
    ha="right"
)

axes[1, 0].set_title("Monthly Sales Trend")
axes[1, 0].set_xlabel("Month")
axes[1, 0].set_ylabel("Total Sales")

# 4. Top 10 Products
top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

# Shorten long product names
short_names = [
    name[:28] + "..." if len(name) > 28 else name
    for name in top_products.index
]

axes[1, 1].barh(
    short_names,
    top_products.values
)

axes[1, 1].set_title("Top 10 Products")
axes[1, 1].set_xlabel("Total Sales")
axes[1, 1].tick_params(axis="y", labelsize=8)

# Final layout
plt.suptitle(
    "RETAIL SALES ANALYSIS DASHBOARD",
    fontsize=18,
    fontweight="bold"
)

plt.tight_layout()
fig.subplots_adjust(hspace=0.50, wspace=1.00, left=0.08, right=0.96)

# Save dashboard
dashboard_path = output_folder / "retail_sales_dashboard.png"

plt.savefig(dashboard_path, dpi=300, bbox_inches="tight")

plt.show()

print("Dashboard created successfully!")
print("Saved at:", dashboard_path)