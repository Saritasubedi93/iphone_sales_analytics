-- Samples a few rows from the key analytical tables for data quality proof.

USE iphone_analytics;

SELECT * FROM silver_sales LIMIT 10;

SELECT * FROM fact_sales LIMIT 10;