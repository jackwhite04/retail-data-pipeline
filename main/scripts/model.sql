CREATE OR REPLACE TABLE master_sales AS
SELECT 
    t.store,
    t.dept,
    t.date,
    t.weekly_sales,
    t.isholiday,
    s.type,
    s.size,
    f.temperature,
    f.fuel_price,
    f.cpi,
    f.unemployment
FROM 'main/data/transformed/train.parquet' AS t
LEFT JOIN 'main/data/transformed/stores.parquet' AS s 
    ON t.store = s.store
LEFT JOIN 'main/data/transformed/features.parquet' AS f 
    ON t.store = f.store AND t.date = f.date;