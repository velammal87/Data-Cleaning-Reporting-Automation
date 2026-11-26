
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import io

from modules.data_quality import assess_data_quality
from modules.data_cleaning import clean_sales_data
from modules.report_generator import generate_excel_report

st.set_page_config(
    page_title="DataClean Pro",
    page_icon="🧹",
    layout="wide"
)

st.markdown("""
<style>
.stApp {background-color: #F5F7FA;}
h1 {color: #17365D;}
h2, h3 {color: #24476B;}
[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #E1E8F0;
}
</style>
""", unsafe_allow_html=True)

st.title("🧹 DataClean Pro")
st.caption("Automated Data Quality, Cleaning & Reporting Platform")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "Overview",
        "Data Upload",
        "Data Quality Assessment",
        "Automated Cleaning",
        "Data Analysis",
        "Automated Reporting"
    ]
)

# Upload data
if "raw_df" not in st.session_state:
    st.session_state.raw_df = None

if "cleaned_df" not in st.session_state:
    st.session_state.cleaned_df = None

if "cleaning_summary" not in st.session_state:
    st.session_state.cleaning_summary = None

# OVERVIEW
if page == "Overview":

    st.header("Application Overview")

    st.write("""
    DataClean Pro automates the process of identifying data quality
    problems, cleaning datasets, analysing results and generating reports.
    """)

    c1, c2, c3 = st.columns(3)

    c1.metric("Core Modules", "6")
    c2.metric("Supported Formats", "CSV / Excel")
    c3.metric("Automation", "End-to-End")

    st.subheader("Workflow")

    st.markdown("""
    1. Upload raw dataset.
    2. Assess data quality.
    3. Identify missing values and duplicates.
    4. Clean and standardise data.
    5. Analyse the cleaned dataset.
    6. Generate downloadable reports.
    """)

# DATA UPLOAD
elif page == "Data Upload":

    st.header("Upload Dataset")

    uploaded_file = st.file_uploader(
        "Upload CSV or Excel file",
        type=["csv", "xlsx", "xls"]
    )

    if uploaded_file:

        try:
            if uploaded_file.name.endswith(".csv"):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)

            st.session_state.raw_df = df
            st.session_state.cleaned_df = None
            st.session_state.cleaning_summary = None

            st.success("Dataset uploaded successfully!")

            c1, c2 = st.columns(2)
            c1.metric("Total Records", len(df))
            c2.metric("Total Columns", len(df.columns))

            st.subheader("Dataset Preview")
            st.dataframe(df.head(20), use_container_width=True)

        except Exception as e:
            st.error(f"Unable to read the file: {e}")

# QUALITY ASSESSMENT
elif page == "Data Quality Assessment":

    st.header("Data Quality Assessment")

    if st.session_state.raw_df is None:
        st.warning("Please upload a dataset first.")

    else:

        report = assess_data_quality(st.session_state.raw_df)

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Records", report["total_records"])
        c2.metric("Missing Values",
                  int(report["missing_values"]["Missing_Count"].sum()))
        c3.metric("Duplicates", report["duplicate_records"])
        c4.metric("Data Completeness",
                  f"{report['data_completeness']:.2f}%")

        st.subheader("Missing Values by Column")
        st.dataframe(
            report["missing_values"],
            use_container_width=True,
            hide_index=True
        )

        fig = px.bar(
            report["missing_values"],
            x="Column",
            y="Missing_Count",
            title="Missing Values Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Other Data Quality Issues")

        st.write("Invalid Quantity:", report["invalid_quantity"])
        st.write("Invalid Unit Price:", report["invalid_price"])
        st.write("Invalid Dates:", report["invalid_dates"])
        st.write("Category Issues:", report["category_issues"])

# AUTOMATED CLEANING
elif page == "Automated Cleaning":

    st.header("Automated Data Cleaning")

    if st.session_state.raw_df is None:
        st.warning("Please upload a dataset first.")

    else:

        st.write("Raw dataset preview")
        st.dataframe(
            st.session_state.raw_df.head(),
            use_container_width=True
        )

        if st.button("Start Automated Cleaning"):

            cleaned, summary = clean_sales_data(
                st.session_state.raw_df
            )

            st.session_state.cleaned_df = cleaned
            st.session_state.cleaning_summary = summary

            st.success("Data cleaning completed!")

        if st.session_state.cleaned_df is not None:

            st.subheader("Cleaning Summary")

            st.json(st.session_state.cleaning_summary)

            st.subheader("Cleaned Dataset")
            st.dataframe(
                st.session_state.cleaned_df,
                use_container_width=True
            )

            csv = st.session_state.cleaned_df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                "Download Cleaned CSV",
                csv,
                "cleaned_data.csv",
                "text/csv"
            )

# DATA ANALYSIS
elif page == "Data Analysis":

    st.header("Cleaned Data Analysis")

    if st.session_state.cleaned_df is None:
        st.warning("Please run Automated Cleaning first.")

    else:

        df = st.session_state.cleaned_df

        c1, c2, c3 = st.columns(3)

        c1.metric("Records", len(df))
        c2.metric(
            "Total Revenue",
            f"₹{df['Total_Amount'].sum():,.0f}"
        )
        c3.metric(
            "Average Transaction",
            f"₹{df['Total_Amount'].mean():,.0f}"
        )

        st.subheader("Category-wise Revenue")

        category = (
            df.groupby("Category")["Total_Amount"]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            category,
            x="Category",
            y="Total_Amount",
            color="Category",
            title="Revenue by Category"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("City-wise Revenue")

        city = (
            df.groupby("City")["Total_Amount"]
            .sum()
            .reset_index()
        )

        fig = px.pie(
            city,
            names="City",
            values="Total_Amount",
            title="Revenue Distribution by City"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Monthly Revenue")

        monthly = df.copy()
        monthly["Date"] = pd.to_datetime(monthly["Date"])

        monthly["Month"] = (
            monthly["Date"].dt.to_period("M").astype(str)
        )

        monthly = (
            monthly.groupby("Month")["Total_Amount"]
            .sum()
            .reset_index()
        )

        fig = px.line(
            monthly,
            x="Month",
            y="Total_Amount",
            markers=True,
            title="Monthly Revenue Trend"
        )

        st.plotly_chart(fig, use_container_width=True)

# AUTOMATED REPORTING
elif page == "Automated Reporting":

    st.header("Automated Excel Reporting")

    if st.session_state.cleaned_df is None:
        st.warning("Please clean the dataset first.")

    else:

        if st.button("Generate Excel Report"):

            try:
                output_path = generate_excel_report(
                    st.session_state.cleaned_df,
                    st.session_state.cleaning_summary
                )

                with open(output_path, "rb") as file:
                    excel_data = file.read()

                st.download_button(
                    "Download Excel Report",
                    excel_data,
                    "sales_automation_report.xlsx",
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )

                st.success("Excel report generated successfully!")

            except Exception as e:
                st.error(f"Report generation failed: {e}")

st.sidebar.divider()
st.sidebar.caption("DataClean Pro | Python Automation Project")
