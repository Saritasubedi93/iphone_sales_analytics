from pyspark.sql.functions import col
from common_utils.spark_utils import get_spark

def load_dim_date(spark):
    sales = spark.table("silver_sales")
    dim_date = sales.select(
        sales["sale_date"].alias("date_key")
    ).distinct()
    dim_date = dim_date.selectExpr(
        "date_key",
        "year(date_key) as year",
        "month(date_key) as month",
        "day(date_key) as day"
    )
    dim_date.write.mode("overwrite").format("parquet").saveAsTable("dim_date")

    if __name__ == "__main__":
        spark = get_spark()
        load_dim_date(spark)