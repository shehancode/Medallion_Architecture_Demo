import os
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("bronze_layer") \
    .getOrCreate()

base_path = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
csv_path = os.path.join(base_path, "../Retail_project/online_retail.csv")
output_path = os.path.join(base_path, "../Retail_project/bronze/raw_orders")

df = spark.read.csv(
    csv_path,
    header=True,
    inferSchema=True
)

df.write.mode("overwrite").parquet(output_path)