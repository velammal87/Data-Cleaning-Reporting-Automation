
import pandas as pd
import numpy as np
from pathlib import Path
import random

random.seed(42)
np.random.seed(42)

# Create 100 sample sales records
n = 100

names = ["Arun", "Priya", "Kumar", "Divya", "Rahul",
         "Meena", "Karthik", "Anitha", "Vijay", "Sneha"]

categories = ["Electronics", "Furniture", "Clothing", "Grocery"]

cities = ["Coimbatore", "Chennai", "Bangalore",
          "Salem", "Madurai"]

data = {
    "Transaction_ID": [f"TXN{i:04d}" for i in range(1, n + 1)],
    "Customer_Name": [random.choice(names) for _ in range(n)],
    "Date": pd.date_range("2025-01-01", periods=n).astype(str),
    "Category": [random.choice(categories) for _ in range(n)],
    "City": [random.choice(cities) for _ in range(n)],
    "Quantity": np.random.randint(1, 20, n),
    "Unit_Price": np.random.randint(100, 5000, n),
    "Total_Amount": np.random.randint(500, 25000, n)
}

df = pd.DataFrame(data)

# Introduce missing values
df.loc[[5, 12, 25], "Customer_Name"] = np.nan
df.loc[[8, 18, 35], "Unit_Price"] = np.nan
df.loc[[10, 22], "City"] = np.nan

# Introduce duplicate records
df = pd.concat([df, df.iloc[[3, 7, 15]]], ignore_index=True)

# Introduce inconsistent category spellings
df.loc[20, "Category"] = "electronics"
df.loc[30, "Category"] = "Furnitures"
df.loc[40, "Category"] = "CLOTHING"

# Introduce inconsistent date formats
df.loc[50, "Date"] = "15/03/2025"
df.loc[60, "Date"] = "March 25, 2025"

# Introduce invalid numerical values
df.loc[70, "Quantity"] = -5
df.loc[80, "Unit_Price"] = -100

# Save raw dataset
output_path = Path("data/raw/sales_raw_data.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("Sample dataset generated successfully!")
print("File:", output_path)
print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("\nFirst five records:")
print(df.head())