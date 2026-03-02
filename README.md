# Retail Sales Intelligence Pipeline

![Sales Dashboard Preview](dashboard_preview.png)

A modular data engineering pipeline that processes 400k+ rows of retail data.

## Overview
This project automates the ingestion, transformation, and visualization of store sales data. 
- **Silver Layer:** Cleaned raw CSVs using **Polars**, handling malformed line endings and null values.
- **Gold Layer:** Modeled a "Master Sales" table in **DuckDB** using SQL joins for high-performance analytics.
- **Frontend:** Built an interactive **Streamlit** dashboard with date and store-level filtering.

## Tech Stack
- **Language:** Python
- **Data Processing:** Polars
- **Database:** DuckDB (SQL)
- **Dashboard:** Streamlit

## Project Structure
- `main/scripts/ingest.py`: Data cleaning and Parquet conversion.
- `main/scripts/model.sql`: SQL logic for joining sales, stores, and features.
- `main/scripts/run_warehouse.py`: Database execution script.
- `main/scripts/dashboard.py`: Streamlit visualization.

## How to Run
1. **Data:** Download the dataset from Kaggle and place CSVs in `data/raw/`.
2. **Ingest:** Run `python main/scripts/ingest.py`.
3. **Model:** Run `python main/scripts/run_warehouse.py`.
4. **View:** Run `streamlit run main/scripts/dashboard.py`.