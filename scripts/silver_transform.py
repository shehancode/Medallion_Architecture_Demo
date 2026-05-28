import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("silver_layer") \
    .getOrCreate()

base_path = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
bronze_path = os.path.join(base_path, "../Retail_project/bronze/raw_orders")
silver_path = os.path.join(base_path, "../Retail_project/silver/clean_orders")

df = spark.read.parquet(bronze_path)

clean_df = df.filter(
    (col("Quantity") > 0) &
    (col("UnitPrice") > 0) &
    (col("CustomerID").isNotNull())
)

silver_df = clean_df.select(
    col("InvoiceNo").alias("order_id"),
    col("StockCode").alias("product_id"),
    col("Description").alias("product_name"),
    col("Quantity").alias("quantity"),
    col("InvoiceDate").alias("order_timestamp"),
    col("CustomerID").alias("customer_id"),
    col("Country").alias("country"),
    col("UnitPrice").alias("unit_price")
)

silver_df.write.mode("overwrite").parquet(silver_path)