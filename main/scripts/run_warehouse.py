import duckdb

db = duckdb.connect("main/data/warehouse/retail_inventory.db")

with open("main/scripts/model.sql", "r") as f:
    sql_query = f.read()

db.execute(sql_query)

print("previewing first 5 rows")

print(db.execute("SELECT * FROM master_sales limit 5").df())