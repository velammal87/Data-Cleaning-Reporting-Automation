import pandas as pd

from modules.report_generator import generate_excel_report
from modules.data_cleaning import clean_sales_data

# Load original data
raw_df = pd.read_csv("data/raw/sales_raw_data.csv")

# Clean data
cleaned_df, cleaning_summary = clean_sales_data(raw_df)

# Generate Excel report
generate_excel_report(cleaned_df, cleaning_summary)