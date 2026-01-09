-- Runs required business queries for revenue by product and by store.

USE iphone_analytics;

-- Total revenue by product.
SELECT
    p.product_name,
    SUM(f.total_amount) AS revenue
FROM fact_sales f
JOIN dim_product p
  ON f.product_id = p.product_id
GROUP BY p.product_name
ORDER BY revenue DESC;

-- Total revenue by store.
SELECT
    s.store_name,
    SUM(f.total_amount) AS revenue
FROM fact_sales f
JOIN dim_store s
  ON f.store_id = s.store_id
GROUP BY s.store_name
ORDER BY revenue DESC;
