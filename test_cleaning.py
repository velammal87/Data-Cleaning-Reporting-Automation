import pandas as pd
from pathlib import Path

from modules.data_cleaning import clean_sales_data

# Load raw data
df = pd.read_csv("data/raw/sales_raw_data.csv")

# Clean data
cleaned_df, summary = clean_sales_data(df)

# Save cleaned data
output_path = Path("data/cleaned/sales_cleaned_data.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

cleaned_df.to_csv(output_path, index=False)

print("\n========== CLEANING SUMMARY ==========")

for key, value in summary.items():
    print(f"{key}: {value}")

print("\nCleaned dataset preview:")
print(cleaned_df.head())

print("\nRemaining missing values:")
print(cleaned_df.isnull().sum())

print("\nCleaned data saved to:", output_path)