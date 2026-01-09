-- Verifies that row counts are consistent across bronze, silver, and fact tables.

USE iphone_analytics;

SELECT COUNT(*) AS bronze_sales_count FROM bronze_sales;

SELECT COUNT(*) AS silver_sales_count FROM silver_sales;

SELECT COUNT(*) AS fact_sales_count FROM fact_sales;