# DataClean Pro – Automated Data Quality, Cleaning & Reporting Platform

## Project Overview

DataClean Pro is a Python-based data automation application developed using Streamlit. It helps users identify data quality issues, clean datasets, analyse results and generate downloadable Excel reports through an interactive interface.

The application demonstrates an end-to-end data preparation and reporting workflow using sales transaction data.

## Key Features

- **Data Upload:** Upload CSV and Excel datasets.
- **Data Quality Assessment:** Identify missing values, duplicate records, invalid numerical values and category inconsistencies.
- **Automated Data Cleaning:** Remove duplicates, handle missing values, standardise categories and correct data formats.
- **Data Analysis:** Explore category-wise revenue, city-wise revenue and monthly trends.
- **Automated Reporting:** Generate downloadable Excel reports with multiple worksheets.
- **Interactive Dashboard:** Access all six modules through a Streamlit interface.

## Technology Stack

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- OpenPyXL
- XlsxWriter

## Application Modules

1. Overview
2. Data Upload
3. Data Quality Assessment
4. Automated Cleaning
5. Data Analysis
6. Automated Reporting

## Project Workflow

1. Upload the raw dataset.
2. Assess the quality of the data.
3. Identify missing values, duplicates and inconsistencies.
4. Clean and standardise the dataset.
5. Analyse the cleaned data.
6. Generate and download Excel reports.

## Project Results

The sample sales dataset contains 103 records and 8 columns.

| Metric | Result |
|---|---:|
| Original records | 103 |
| Cleaned records | 100 |
| Duplicate records removed | 3 |
| Missing values remaining | 0 |
| Excel report | Generated successfully |

## Project Structure

```text
Data_Cleaning_Reporting_Automation/
│
├── app.py
├── generate_sample_data.py
├── requirements.txt
│
├── data/
│   ├── raw/
│   └── cleaned/
│
├── modules/
│   ├── data_quality.py
│   ├── data_cleaning.py
│   └── report_generator.py
│
└── reports/
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Data_Cleaning_Reporting_Automation.git
```

### 2. Navigate to the project folder

```bash
cd Data_Cleaning_Reporting_Automation
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser at:

`http://localhost:8501`

## Future Enhancements

- Support for additional dataset formats.
- Customisable data-cleaning rules.
- Database connectivity.
- Automated scheduled reports.
- Advanced data-quality visualisation.
- Machine learning-based anomaly detection.

## Project Purpose

This project demonstrates practical applications of Python programming, data preprocessing, data analytics, visualisation and reporting automation.

**Note:** The initial demonstration uses a synthetic sales dataset. Results may vary when users upload their own datasets.