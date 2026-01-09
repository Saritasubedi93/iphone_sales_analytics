from common_utils.spark_utils import get_spark

def bronze_ingestion(spark, csv_path, table_name):
    # Drop table if it already exists so location can be reused
    spark.sql(f"DROP TABLE IF EXISTS bronze_{table_name}")

    df = (
        spark.read
        .option("header", "true")
        .csv(csv_path)
    )

    (
        df.write
        .mode("overwrite")
        .format("parquet")
        .saveAsTable(f"bronze_{table_name}")

    )

    return f"bronze_{table_name}"


if __name__ == "__main__":
    spark = get_spark()

    bronze_ingestion(spark, "hdfs://0.0.0.0:54310/data/iphone/customers.csv", "customers")
