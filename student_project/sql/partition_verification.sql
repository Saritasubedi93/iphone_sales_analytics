-- Confirms that silver_sales and fact_sales are partitioned correctly.

USE iphone_analytics;

SHOW PARTITIONS silver_sales;

SHOW PARTITIONS fact_sales;