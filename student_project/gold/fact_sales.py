from pyspark.sql.functions import col
from common_utils.spark_utils import get_spark

def load_fact_sales(spark):
    sales = spark.table("silver_sales")
    products = spark.table("silver_products")

    fact_df = (
        sales.join(products, "product_id")
             .withColumn("total_amount", col("quantity") * col("unit_price"))
             .select(
                 "sale_id",
                 "customer_id",
                 "product_id",
                 "store_id",
                 col("sale_date").alias("date_key"),
                 "quantity",
                 "total_amount"
             )
    )

    (
        fact_df.write
        .mode("overwrite")
        .partitionBy("date_key")
        .format("parquet")
        .saveAsTable("fact_sales")
    )

if __name__ == "__main__":
    spark = get_spark()
    load_fact_sales(spark)