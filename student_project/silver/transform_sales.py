from pyspark.sql.functions import col, to_date
from common_utils.spark_utils import get_spark

def silver_sales_transform(spark):
    df = spark.table("bronze_sales")

    clean_df = (
        df.withColumn("sale_id", col("sale_id").cast("int"))
          .withColumn("product_id", col("product_id").cast("int"))
          .withColumn("customer_id", col("customer_id").cast("int"))
          .withColumn("store_id", col("store_id").cast("int"))
          .withColumn("quantity", col("quantity").cast("int"))
          .withColumn("sale_date", to_date(col("sale_date")))
    )

    (
        clean_df.write
        .mode("overwrite")
        .partitionBy("sale_date")
        .format("parquet")
        .saveAsTable("silver_sales")
    )

    return "silver_sales"

if __name__ == "__main__":
    spark = get_spark()
    silver_sales_transform(spark)
