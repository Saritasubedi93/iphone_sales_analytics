from pyspark.sql.functions import col
from common_utils.spark_utils import get_spark

def load_dim_customer(spark):
    df = spark.table("silver_customers")
    df.write.mode("overwrite").format("parquet").saveAsTable("dim_customer")

if __name__ == "__main__":
    spark = get_spark()
    load_dim_customer(spark)