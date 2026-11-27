import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

#Load dataset
df = pd.read_csv("data/sample - Superstore.csv", encoding= "latin1")

#create output folder
os.makedirs("outputs", exist_ok=True)
os.makedirs("dashboard", exist_ok=True)

#displat dataset information
print("Dataset loaded successfully!")
print("Shape:", df.shape)

print("\nFirst 5 rows:")
print(df.head())

print("\nColumns names:")
print(df.columns.tolist())

# 1. Category-wise Sales Chart

category_sales = df.groupby("Category")["Sales"].sum().reset_index()

plt.figure(figsize=(9, 5))
sns.barplot(
    data=category_sales,
    x="Category", 
    y="Sales"
)

plt.title("Total Sales by Category")
plt.xlabel("Product Category")
plt.ylabel("Total Sales")
plt.tight_layout()

plt.savefig("outputs/category_sales.png", dpi=300)
plt.show()

print("Category-wise sales chart saved!")

# 2. Region-wise Sales Chart

region_sales = df.groupby("Region")["Sales"].sum().reset_index()

plt.figure(figsize=(9, 5))
sns.barplot(
    data=region_sales,
    x="Region",
    y="Sales"
)

plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()

plt.savefig("outputs/region_sales.png", dpi=300)
plt.show()

print("Region-wise sales chart saved!")

# 3. Monthly Sales Trend

df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales"].sum().reset_index()

plt.figure(figsize=(12, 5))
sns.lineplot(
    data=monthly_sales,
    x="Month",
    y="Sales",
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=90)
plt.tight_layout()

plt.savefig("outputs/monthly_sales_trend.png", dpi=300)
plt.show()

print("Monthly sales trend chart saved!")

# 4. Profit by Category

category_profit = df.groupby("Category")["Profit"].sum().reset_index()

plt.figure(figsize=(9, 5))
sns.barplot(
    data=category_profit,
    x="Category",
    y="Profit"
)

plt.title("Total Profit by Category")
plt.xlabel("Product Category")
plt.ylabel("Total Profit")
plt.tight_layout()

plt.savefig("outputs/profit_by_category.png", dpi=300)
plt.show()

print("Profit by category chart saved!")

# 5. Sales vs Profit

plt.figure(figsize=(9, 5))

sns.scatterplot(
    data=df,
    x="Sales",
    y="Profit",
    hue="Category",
    alpha=0.6
)

plt.title("Sales vs Profit by Category")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.tight_layout()

plt.savefig("outputs/sales_vs_profit.png", dpi=300)
plt.show()

print("Sales vs Profit chart saved!")

# 6. Create Combined Dashboard

fig, axes = plt.subplots(2, 2, figsize=(15, 10))

# Category Sales
sns.barplot(
    data=category_sales,
    x="Category",
    y="Sales",
    ax=axes[0, 0]
)
axes[0, 0].set_title("Sales by Category")

# Region Sales
sns.barplot(
    data=region_sales,
    x="Region",
    y="Sales",
    ax=axes[0, 1]
)
axes[0, 1].set_title("Sales by Region")

# Category Profit
sns.barplot(
    data=category_profit,
    x="Category",
    y="Profit",
    ax=axes[1, 0]
)
axes[1, 0].set_title("Profit by Category")

# Monthly Sales
sns.lineplot(
    data=monthly_sales,
    x="Month",
    y="Sales",
    marker="o",
    ax=axes[1, 1]
)
axes[1, 1].set_title("Monthly Sales Trend")
axes[1, 1].tick_params(axis="x", rotation=90)

fig.suptitle("Superstore Sales Analysis Dashboard", fontsize=16)
plt.tight_layout()

plt.savefig("dashboard/superstore_dashboard.png", dpi=300)
plt.show()

print("Dashboard created successfully!")