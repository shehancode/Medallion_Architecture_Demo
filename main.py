from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("month2_week1_day1") \
    .getOrCreate()

df = spark.read.csv(
    "online_retail.csv",
    header=True,
    inferSchema=True
)

print("Schema:")
df.printSchema()

clean_df = df.filter(
    (col("Quantity") > 0) &
    (col("UnitPrice") > 0)
)

sales_by_country = clean_df.groupBy("Country").sum("Quantity")

print("Before action")
sales_by_country.show(10)

print("Execution plan:")
sales_by_country.explain(True)

spark.stop()