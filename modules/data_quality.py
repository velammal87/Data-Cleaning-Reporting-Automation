
import pandas as pd


def assess_data_quality(df):

    report = {}

    # Basic dataset information
    report["total_records"] = len(df)
    report["total_columns"] = len(df.columns)

    # Missing values
    missing = df.isnull().sum()

    missing_report = pd.DataFrame({
        "Column": missing.index,
        "Missing_Count": missing.values,
        "Missing_Percentage": (
            missing.values / len(df) * 100
        ).round(2)
    })

    # Duplicate records
    duplicate_count = int(df.duplicated().sum())

    # Invalid numerical values
    invalid_quantity = 0
    invalid_price = 0

    if "Quantity" in df.columns:
        invalid_quantity = int(
            (pd.to_numeric(df["Quantity"], errors="coerce") < 0).sum()
        )

    if "Unit_Price" in df.columns:
        invalid_price = int(
            (pd.to_numeric(df["Unit_Price"], errors="coerce") < 0).sum()
        )

    # Date validation
    invalid_dates = 0

    if "Date" in df.columns:
        parsed_dates = pd.to_datetime(
            df["Date"],
            errors="coerce",
            format="mixed"
        )
        invalid_dates = int(parsed_dates.isna().sum())

    # Category consistency
    category_issues = 0

    if "Category" in df.columns:
        normalized = df["Category"].dropna().astype(str).str.strip().str.lower()
        category_issues = int(
            normalized.nunique() - normalized.map(
                df["Category"].dropna().astype(str).str.strip().str.lower()
            ).nunique()
        ) if False else int(
            sum(
                str(value).strip() not in
                ["Electronics", "Furniture", "Clothing", "Grocery"]
                for value in df["Category"].dropna().unique()
            )
        )

    # Data completeness
    total_cells = df.shape[0] * df.shape[1]
    missing_cells = int(df.isnull().sum().sum())

    completeness = (
        ((total_cells - missing_cells) / total_cells) * 100
        if total_cells else 0
    )

    # Store report
    report["missing_values"] = missing_report
    report["duplicate_records"] = duplicate_count
    report["invalid_quantity"] = invalid_quantity
    report["invalid_price"] = invalid_price
    report["invalid_dates"] = invalid_dates
    report["category_issues"] = category_issues
    report["data_completeness"] = round(completeness, 2)

    return report
