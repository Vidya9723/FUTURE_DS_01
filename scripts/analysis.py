import pandas as pd

df = pd.read_csv("data/cleaned/superstore_cleaned.csv")

print("\n===== BUSINESS KPI SUMMARY =====")

print("Total Sales: $", round(df["Sales"].sum(), 2))
print("Total Profit: $", round(df["Profit"].sum(), 2))
print("Total Orders:", df["Order ID"].nunique())

print("\n===== TOP 10 PRODUCTS BY SALES =====")
top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products)

print("\n===== SALES BY CATEGORY =====")
print(df.groupby("Category")["Sales"].sum())

print("\n===== PROFIT BY CATEGORY =====")
print(df.groupby("Category")["Profit"].sum())

print("\n===== SALES BY REGION =====")
print(df.groupby("Region")["Sales"].sum())

print("\n===== PROFIT BY REGION =====")
print(df.groupby("Region")["Profit"].sum())