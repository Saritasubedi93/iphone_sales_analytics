from pyspark.sql.functions import col, to_date
from common_utils.spark_utils import get_spark

def silver_products_transform(spark):
    df = spark.table("bronze_products")
    clean_df = (
        df.withColumn("product_id",col("product_id").cast("int"))
        .filter(col("product_id").isNotNull())
    )

    (
        clean_df.write
        .mode("overwrite")
        .format("parquet")
        .saveAsTable("silver_products")
    )

    return "silver_products"

if __name__ == "__main__":
    spark = get_spark()
    silver_products_transform(spark)