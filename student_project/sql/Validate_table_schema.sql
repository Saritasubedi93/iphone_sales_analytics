-- Validates schema, format, and location of the main Hive tables.

USE iphone_analytics;

DESCRIBE FORMATTED silver_sales;

DESCRIBE FORMATTED fact_sales;