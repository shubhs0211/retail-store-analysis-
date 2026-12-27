# Retail Sales Analysis (SQL, Pandas, Power BI)

Practice project on a **synthetic** dataset of 2025 retail orders from four cities.

## Questions
- What are total revenue, profit and margin?
- Which categories and products drive revenue?
- How does revenue change month to month?
- How do discounts affect profit margin?

## Workflow
1. `generate_data.py` creates raw data with duplicates, blanks and messy text.
2. `clean_and_load.py` cleans it with Pandas, loads SQLite and runs `sql/analysis.sql`.
3. Results are saved in `output/`; the dashboard is built from `data/clean_sales.csv`.

## Run
    pip install -r requirements.txt
    python scripts/generate_data.py
    python scripts/clean_and_load.py
