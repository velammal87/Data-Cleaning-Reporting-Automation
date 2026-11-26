
import pandas as pd


def clean_sales_data(df):

    cleaned = df.copy()

    original_records = len(cleaned)

    # 1. Remove duplicate records
    cleaned = cleaned.drop_duplicates()

    # 2. Standardise text columns
    text_columns = ["Customer_Name", "City", "Category"]

    for col in text_columns:
        cleaned[col] = cleaned[col].astype("string").str.strip()

    # 3. Handle missing text values
    cleaned["Customer_Name"] = cleaned["Customer_Name"].fillna("Unknown")
    cleaned["City"] = cleaned["City"].fillna("Unknown")

    # 4. Standardise categories
    category_mapping = {
        "electronics": "Electronics",
        "furniture": "Furniture",
        "furnitures": "Furniture",
        "clothing": "Clothing",
        "grocery": "Grocery"
    }

    cleaned["Category"] = (
        cleaned["Category"]
        .str.lower()
        .map(category_mapping)
        .fillna("Other")
    )

    # 5. Convert dates into standard format
    cleaned["Date"] = pd.to_datetime(
        cleaned["Date"],
        errors="coerce",
        format="mixed"
    )

    # 6. Convert numerical columns
    numeric_columns = ["Quantity", "Unit_Price", "Total_Amount"]

    for col in numeric_columns:
        cleaned[col] = pd.to_numeric(
            cleaned[col], errors="coerce"
        )

    # 7. Replace invalid negative numerical values
    cleaned.loc[cleaned["Quantity"] < 0, "Quantity"] = pd.NA
    cleaned.loc[cleaned["Unit_Price"] < 0, "Unit_Price"] = pd.NA

    # 8. Fill missing numerical values using median
    for col in ["Quantity", "Unit_Price"]:
        median_value = cleaned[col].median()
        cleaned[col] = cleaned[col].fillna(median_value)

    # 9. Remove records with invalid dates or missing IDs
    cleaned = cleaned.dropna(
        subset=["Transaction_ID", "Date"]
    )

    # 10. Recalculate total amount
    cleaned["Total_Amount"] = (
        cleaned["Quantity"] * cleaned["Unit_Price"]
    ).round(2)

    cleaned["Quantity"] = cleaned["Quantity"].round().astype(int)

    # 11. Standardise date format
    cleaned["Date"] = cleaned["Date"].dt.strftime("%Y-%m-%d")

    cleaning_summary = {
        "Original_Records": original_records,
        "Final_Records": len(cleaned),
        "Duplicates_Removed": original_records - len(df.drop_duplicates()),
        "Records_Removed": original_records - len(cleaned),
        "Missing_Values_Remaining": int(
            cleaned.isnull().sum().sum()
        )
    }

    return cleaned, cleaning_summary
