from pyspark.sql.functions import col
from common_utils.spark_utils import get_spark

def load_dim_product(spark):
    df = spark.table("silver_products")
    df.write.mode("overwrite").format("parquet").saveAsTable("dim_product")


if __name__ == "__main__":
    spark = get_spark()
    load_dim_product(spark)
