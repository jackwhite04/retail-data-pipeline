import polars as pls
import os
os.makedirs("main/data/transformed", exist_ok=True)
print("Starting ingestion...")
train_df = pls.read_csv("main/data/raw/train.csv")
train_df = train_df.select(pls.all().name.to_lowercase())


features_df = pls.read_csv("main/data/raw/features.csv", null_values="NA")
features_df = features_df.select(pls.all().name.to_lowercase())


stores_df = pls.read_csv("main/data/raw/stores.csv", new_columns=["store", "type", "size"])


if stores_df.height < 10: 
    import pathlib
    content = pathlib.Path("main/data/raw/stores.csv").read_text().replace('\r', '\n')
    stores_df = pls.read_csv(content.encode()).select(pls.all().name.to_lowercase())


stores_df = stores_df[["store", "type", "size"]]


print("Transforming dates...")

train_df = train_df.with_columns(pls.col("date").str.to_date("%Y-%m-%d"))
features_df = features_df.with_columns(pls.col("date").str.to_date("%Y-%m-%d"))


print("Saving to transformed")
train_df.write_parquet("main/data/transformed/train.parquet")
features_df.write_parquet("main/data/transformed/features.parquet")
stores_df.write_parquet("main/data/transformed/stores.parquet")

