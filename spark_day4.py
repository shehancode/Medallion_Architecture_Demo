from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("month2_week1_day4") \
    .getOrCreate()

df = spark.read.csv(
    "online_retail.csv",
    header=True,
    inferSchema=True
)

filtered = df.filter(
    (col("Quantity") > 0) &
    (col("UnitPrice") > 0)
)

filtered.cache()

filtered.count()



filtered.groupBy("Country").sum("Quantity").show()

filtered.groupBy("StockCode").sum("Quantity").show()

filtered.explain(True)