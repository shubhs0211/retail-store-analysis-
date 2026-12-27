"""Creates a synthetic (practice) retail sales dataset with deliberate data issues."""
import numpy as np, pandas as pd

rng = np.random.default_rng(42)
n = 3000
products = {"Laptop": ("Electronics", 45000), "Headphones": ("Electronics", 1500),
            "Office Chair": ("Furniture", 6500), "Desk": ("Furniture", 8000),
            "Notebook Pack": ("Stationery", 250), "Pen Set": ("Stationery", 150)}
names = rng.choice(list(products), n, p=[.08, .22, .12, .08, .25, .25])
df = pd.DataFrame({
    "order_id": np.arange(1001, 1001 + n),
    "order_date": pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), "D"),
    "city": rng.choice(["Pune", "Mumbai", "Nashik", "Nagpur"], n, p=[.35, .35, .15, .15]),
    "product": names,
    "category": [products[p][0] for p in names],
    "quantity": rng.integers(1, 6, n),
    "unit_price": [products[p][1] for p in names],
    "discount_pct": rng.choice([0, 5, 10, 20], n, p=[.4, .25, .2, .15]).astype(float),
})
df["profit_margin_pct"] = 28 - df["discount_pct"] + rng.normal(0, 3, n).round(1)
df.loc[rng.choice(n, 90, replace=False), "discount_pct"] = np.nan      # missing values
idx = rng.choice(n, 120, replace=False)
df.loc[idx, "city"] = " " + df.loc[idx, "city"].str.lower()            # messy text
df = pd.concat([df, df.sample(40, random_state=1)])                    # duplicates
df.to_csv("data/raw_sales.csv", index=False)
