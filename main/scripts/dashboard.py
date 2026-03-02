import streamlit as st
import duckdb
import pandas as pd
import streamlit as st
import duckdb

st.title("🛒 Simple Sales Tracker")


db = duckdb.connect("main/data/warehouse/retail_inventory.db")

dates = db.execute("SELECT MIN(date), MAX(date) FROM master_sales").fetchone()
min_date, max_date = dates[0], dates[1]


start_date, end_date = st.slider(
    "Select Date Range",
    min_value=min_date,
    max_value=max_date,
    value=(min_date, max_date)
)


store_list = db.execute("SELECT DISTINCT store FROM master_sales ORDER BY store").df()
selected_store = st.selectbox("Which store?", store_list)


query = f"""
    SELECT date, weekly_sales 
    FROM master_sales 
    WHERE store = {selected_store} 
    AND date BETWEEN '{start_date}' AND '{end_date}'
    ORDER BY date
"""
df = db.execute(query).df()


st.line_chart(df.set_index('date'))