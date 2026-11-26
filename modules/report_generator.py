
import pandas as pd
from pathlib import Path


def generate_excel_report(cleaned_df, cleaning_summary):

    output_path = Path("reports/sales_automation_report.xlsx")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    df = cleaned_df.copy()

    df["Date"] = pd.to_datetime(df["Date"])

    # Executive summary
    summary = pd.DataFrame({
        "Metric": [
            "Total Cleaned Records",
            "Total Sales Revenue",
            "Average Transaction Value",
            "Total Quantity Sold",
            "Unique Customers",
            "Unique Categories",
            "Unique Cities"
        ],
        "Value": [
            len(df),
            df["Total_Amount"].sum(),
            df["Total_Amount"].mean(),
            df["Quantity"].sum(),
            df["Customer_Name"].nunique(),
            df["Category"].nunique(),
            df["City"].nunique()
        ]
    })

    # Category analysis
    category_report = (
        df.groupby("Category")
        .agg(
            Total_Transactions=("Transaction_ID", "count"),
            Total_Quantity=("Quantity", "sum"),
            Total_Revenue=("Total_Amount", "sum")
        )
        .reset_index()
        .sort_values("Total_Revenue", ascending=False)
    )

    # City analysis
    city_report = (
        df.groupby("City")
        .agg(
            Total_Transactions=("Transaction_ID", "count"),
            Total_Revenue=("Total_Amount", "sum")
        )
        .reset_index()
        .sort_values("Total_Revenue", ascending=False)
    )

    # Cleaning summary
    cleaning_report = pd.DataFrame({
        "Cleaning Metric": cleaning_summary.keys(),
        "Result": cleaning_summary.values()
    })

    # Data quality report
    quality_report = pd.DataFrame({
        "Column": df.columns,
        "Missing Values": df.isnull().sum().values,
        "Data Type": df.dtypes.astype(str).values
    })

    # Generate Excel workbook
    with pd.ExcelWriter(output_path, engine="xlsxwriter") as writer:

        summary.to_excel(
            writer, sheet_name="Executive Summary", index=False
        )

        df.to_excel(
            writer, sheet_name="Cleaned Data", index=False
        )

        quality_report.to_excel(
            writer, sheet_name="Data Quality", index=False
        )

        category_report.to_excel(
            writer, sheet_name="Category Analysis", index=False
        )

        city_report.to_excel(
            writer, sheet_name="City Analysis", index=False
        )

        cleaning_report.to_excel(
            writer, sheet_name="Cleaning Summary", index=False
        )

        workbook = writer.book

        header_format = workbook.add_format({
            "bold": True,
            "bg_color": "#17365D",
            "font_color": "white",
            "border": 1,
            "text_wrap": True
        })

        for sheet_name, worksheet in writer.sheets.items():

            worksheet.freeze_panes(1, 0)
            worksheet.set_default_row(20)

            for col_num, column in enumerate(
                worksheet.table[0] if hasattr(worksheet, "table") else []
            ):
                pass

            worksheet.set_column("A:Z", 20)

            # Format first-row headers
            worksheet.set_row(0, 25, header_format)

    print("Excel report generated successfully!")
    print("Saved at:", output_path)

    return output_path
