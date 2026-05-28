import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum

spark = SparkSession.builder \
    .appName("gold_layer") \
    .getOrCreate()

base_path = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
silver_path = os.path.join(base_path, "../Retail_project/silver/clean_orders")

df = spark.read.parquet(silver_path).cache()

sales_df = df.withColumn(
    "revenue",
    col("quantity") * col("unit_price")
)

sales_by_country = sales_df.groupBy("country").agg(
    sum("revenue").alias("total_revenue")
)

customer_revenue = sales_df.groupBy("customer_id").agg(
    sum("revenue").alias("customer_revenue")
)

sales_by_country.write \
    .mode("overwrite") \
    .partitionBy("country") \
    .parquet(os.path.join(base_path, "../Retail_project/gold/sales_by_country"))

customer_revenue.write.mode("overwrite").parquet(
    os.path.join(base_path, "../Retail_project/gold/customer_revenue")
)