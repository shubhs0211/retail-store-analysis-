"""Cleans raw data with Pandas, loads it into SQLite and runs the SQL analysis."""
import sqlite3
import pandas as pd

df = pd.read_csv("data/raw_sales.csv")
print("Raw rows:", len(df))
df = df.drop_duplicates(subset="order_id")
df["city"] = df["city"].str.strip().str.title()
# Assumption: a blank discount means no discount was given
df["discount_pct"] = df["discount_pct"].fillna(0)
df["revenue"] = (df["quantity"] * df["unit_price"] * (1 - df["discount_pct"] / 100)).round(2)
df["profit"] = (df["revenue"] * df["profit_margin_pct"] / 100).round(2)
df.to_csv("data/clean_sales.csv", index=False)
print("Clean rows:", len(df))

with sqlite3.connect("data/sales.db") as con:
    df.to_sql("sales", con, if_exists="replace", index=False)
    for block in open("sql/analysis.sql").read().split(";"):
        if "SELECT" not in block:
            continue
        name = block.split("-- name:")[1].split()[0]
        result = pd.read_sql(block, con)
        result.to_csv(f"output/{name}.csv", index=False)
        print(f"\n== {name} ==\n{result.to_string(index=False)}")
