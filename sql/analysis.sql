-- name: kpis  (overall performance)
SELECT COUNT(*) AS orders, ROUND(SUM(revenue)) AS revenue, ROUND(SUM(profit)) AS profit,
       ROUND(100.0 * SUM(profit) / SUM(revenue), 1) AS margin_pct
FROM sales;

-- name: category_performance
SELECT category, ROUND(SUM(revenue)) AS revenue, ROUND(SUM(profit)) AS profit,
       ROUND(100.0 * SUM(profit) / SUM(revenue), 1) AS margin_pct
FROM sales GROUP BY category ORDER BY revenue DESC;

-- name: monthly_trend  (window function: month-on-month growth)
WITH m AS (SELECT strftime('%Y-%m', order_date) AS month, SUM(revenue) AS revenue
           FROM sales GROUP BY month)
SELECT month, ROUND(revenue) AS revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY month))
             / LAG(revenue) OVER (ORDER BY month), 1) AS growth_pct
FROM m ORDER BY month;

-- name: discount_impact
SELECT discount_pct, COUNT(*) AS orders,
       ROUND(100.0 * SUM(profit) / SUM(revenue), 1) AS margin_pct
FROM sales GROUP BY discount_pct ORDER BY discount_pct;

-- name: top_product_per_city  (CTE + RANK)
WITH p AS (SELECT city, product, SUM(revenue) AS revenue,
                  RANK() OVER (PARTITION BY city ORDER BY SUM(revenue) DESC) AS rnk
           FROM sales GROUP BY city, product)
SELECT city, product, ROUND(revenue) AS revenue FROM p WHERE rnk = 1 ORDER BY city;
