import pandas as pd
import matplotlib.pyplot as plt
import os

# Create charts folder
os.makedirs("visuals/charts", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("data/cleaned/superstore_cleaned.csv")

# Sales by Category
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(7, 7))
category_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Sales by Category")
plt.ylabel("")
plt.savefig("visuals/charts/category_sales.png")
plt.close()

# Sales by Region
region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar")
plt.title("Sales by Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("visuals/charts/region_sales.png")
plt.close()

# Top 10 Products
top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 5))
top_products.plot(kind="bar")
plt.title("Top 10 Products by Sales")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("visuals/charts/top_products.png")
plt.close()

print("Charts created successfully!")