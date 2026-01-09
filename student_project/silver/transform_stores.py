from common_utils.spark_utils import get_spark
from pyspark.sql.functions import col, to_date
def silver_stores_transform(spark):
    df = spark.table("bronze_stores")
    clean_df = (df.withColumn("store_id", col("store_id").cast("int"))
                .filter(col("store_id").isNotNull())
    )

    (
        clean_df.write
        .mode("overwrite")
        .format("parquet")
        .saveAsTable("iphone_analytics.silver_stores")
    )
    return "silver_stores"

if __name__ == "__main__":
    spark = get_spark()
    silver_stores_transform(spark)