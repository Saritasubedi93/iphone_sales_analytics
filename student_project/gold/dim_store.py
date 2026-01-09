from pyspark.sql.functions import col
from common_utils.spark_utils import get_spark

def load_dim_store(spark):
    df = spark.table("silver_stores")
    df.write.mode("overwrite").format("parquet").saveAsTable("dim_store")

if __name__ == "__main__":
    spark = get_spark()
    load_dim_store(spark)
