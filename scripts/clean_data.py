# Program 2: Retail Sales Data Cleaning

import pandas as pd
from pathlib import Path

# Locate project folder
project_folder = Path(__file__).resolve().parents[1]

# Load dataset
file_path = project_folder / "data" / "raw" / "Sample - Superstore.csv"

df = pd.read_csv(file_path, encoding="cp1252")

# 1. Display missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 2. Check duplicate records
print("\n--- DUPLICATE RECORDS ---")
print("Duplicates:", df.duplicated().sum())

# 3. Remove duplicate records
df = df.drop_duplicates()

# 4. Convert date columns
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# 5. Check data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# 6. Save cleaned dataset
output_path = project_folder / "data" / "processed" / "cleaned_sales.csv"

df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("Final dataset shape:", df.shape)