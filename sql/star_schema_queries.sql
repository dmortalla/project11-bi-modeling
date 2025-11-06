-- Verify Star Schema Joins
SELECT
  p.category,
  d.year,
  d.month_name,
  SUM(f.revenue) AS total_revenue
FROM fact_sales AS f
JOIN dim_products AS p ON f.product_key = p.product_key
JOIN dim_date AS d ON f.date_key = d.date_key
GROUP BY p.category, d.year, d.month_name
ORDER BY d.year, d.month;
