import pandas as pd
import os

# Create cleaned folder if it doesn't exist
os.makedirs("data/cleaned", exist_ok=True)

# Load dataset
df = pd.read_csv("data/raw/superstore.csv", encoding="latin1")

print("Dataset loaded successfully!")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Remove duplicates
df.drop_duplicates(inplace=True)

# Remove missing values
df.dropna(inplace=True)

# Convert date columns
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], errors="coerce")

# Remove rows with invalid dates
df.dropna(subset=["Order Date", "Ship Date"], inplace=True)

# Create additional columns
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month_name()

# Save cleaned dataset
output_file = "data/cleaned/superstore_cleaned.csv"
df.to_csv(output_file, index=False)

print("\nData cleaned successfully!")
print("Cleaned file saved at:", output_file)
print("Final Shape:", df.shape)