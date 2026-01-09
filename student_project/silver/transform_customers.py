from common_utils.spark_utils import get_spark
from pyspark.sql.functions import col, to_date

def silver_customers_transform(spark):
    df = spark.table("bronze_customers")

    clean_df = (
        df.withColumn("customer_id", col("customer_id").cast("int"))
        .filter(col("customer_id").isNotNull())
    )

    (
        clean_df.write
        .mode("overwrite")
        .format("parquet")
        .saveAsTable("silver_customers")
    )
    return "silver_customers"

if __name__ == "__main__":
    spark = get_spark()
    silver_customers_transform(spark)