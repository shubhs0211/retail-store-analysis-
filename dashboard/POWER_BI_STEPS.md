# Power BI dashboard
1. Get Data > Text/CSV > `data/clean_sales.csv` > Load.
2. Check that `order_date` is type Date.
3. Create these measures (New measure):
   - `Total Revenue = SUM(clean_sales[revenue])`
   - `Total Profit = SUM(clean_sales[profit])`
   - `Profit Margin % = DIVIDE([Total Profit], [Total Revenue])` (format as %)
   - `Total Orders = DISTINCTCOUNT(clean_sales[order_id])`
4. Visuals:
   - 4 cards: the four measures
   - Line chart: order_date (month) vs Total Revenue
   - Bar chart: category vs Total Revenue
   - Column chart: discount_pct (Don't summarize) vs Profit Margin %
   - Matrix: city x product, Total Revenue
   - Slicers: city, category
5. Save as `dashboard/sales_dashboard.pbix`, add a screenshot `dashboard.png`.
