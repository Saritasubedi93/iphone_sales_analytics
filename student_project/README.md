# iPhone Sales Analytics Platform

A small end‑to‑end data engineering project that ingests iPhone sales CSV files into HDFS, processes them with PySpark, and exposes analytics-ready Hive tables organized in a Medallion Architecture (bronze → silver → gold).

## Problem Overview

An electronics retailer wants to analyze iPhone sales across customers, products, stores, and time. The raw data arrives daily as CSV files and is stored in HDFS. The goal is to:

- Ingest raw CSVs reliably.
- Clean and standardize the data.
- Build a Hive star schema for reporting on revenue, product performance, and store performance.

## Solution Architecture

**Technologies**

- Storage: HDFS  
- Processing: PySpark  
- Warehouse: Hive  
- File format: CSV → Parquet  
- Modeling: Medallion Architecture + Star Schema [file:1]

**Layers**

- **Bronze layer (raw ingestion)**  
  - Reads CSVs from HDFS (`customers.csv`, `products.csv`, `stores.csv`, `sales.csv`).  
  - Writes raw Parquet Hive tables: `bronze_customers`, `bronze_products`, `bronze_stores`, `bronze_sales`. [file:1]

- **Silver layer (clean & standardized)**  
  - Casts IDs and numeric fields to correct types.  
  - Parses dates in `silver_sales` and filters out invalid rows.  
  - Writes cleaned Hive tables: `silver_customers`, `silver_products`, `silver_stores`, `silver_sales` (partitioned by sale date). [file:1]

- **Gold layer (star schema)**  
  - Dimensions: `dim_customer`, `dim_product`, `dim_store`, `dim_date`.  
  - Fact: `fact_sales`, partitioned by `date_key`, with `total_amount = quantity * unit_price`.  
  - Supports typical BI queries: revenue by product, revenue by store, time‑based trends. [file:1]


#   **How to Run**
1. Start services 
    (cd ~/startApps
    ./restartHive.sh)

2. Run bronze ingestion
   -(cd ~/pycharmprojects/iphone_analytics_project)
   -(PYTHONPATH=$(pwd) spark-submit student_project/bronze/ingest_customers.py)
   -(run all bronze ingestion file one by one)

3. Run silver transformations and gold/star schema loaders in similar way
4. Run key Hive queries optionally from sql folder
## Repository Layout


```text
common_utils/
  spark_utils.py          # SparkSession with Hive support, selects iphone_analytics DB

student_project/
  bronze/
    ingest_customers.py
    ingest_products.py
    ingest_stores.py
    ingest_sales.py
  silver/
    transform_customers.py
    transform_products.py
    transform_stores.py
    transform_sales.py
  gold/
    dim_customers.py
    dim_products.py
    dim_stores.py
    dim_date.py
    fact_sales.py
  sql/
    show_databases_and_tables.sql
    Validate_table_schema.sql
    partition_verification.sql
    row_count_validation.sql
    data_sampling.sql
    business_queries.sql
    gold_tables_describe.sql

 
