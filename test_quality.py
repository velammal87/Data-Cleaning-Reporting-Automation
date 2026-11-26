import pandas as pd
from modules.data_quality import assess_data_quality

# Load raw dataset
df = pd.read_csv("data/raw/sales_raw_data.csv")

# Assess data quality
report = assess_data_quality(df)

print("\n========== DATA QUALITY REPORT ==========")

print("Total Records:", report["total_records"])
print("Total Columns:", report["total_columns"])

print("\nMissing Values:")
print(report["missing_values"].to_string(index=False))

print("\nDuplicate Records:", report["duplicate_records"])
print("Invalid Quantity:", report["invalid_quantity"])
print("Invalid Unit Price:", report["invalid_price"])
print("Invalid Dates:", report["invalid_dates"])
print("Category Issues:", report["category_issues"])

print("\nData Completeness:", report["data_completeness"], "%")

print("\n=========================================")