from pyspark.sql import SparkSession

def get_spark():
    """
    Create a SparkSession with Hive support and use the iphone_analytics database.
    """
    spark = (
        SparkSession.builder
        .appName("iphone_analytics")
        .enableHiveSupport()
        .getOrCreate()
    )

    # Make sure the database exists and is selected
    spark.sql("CREATE DATABASE IF NOT EXISTS iphone_analytics")
    spark.sql("USE iphone_analytics")

    return spark
