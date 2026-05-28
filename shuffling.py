from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("month2_week1_day2") \
    .getOrCreate()

df = spark.read.csv(
    "online_retail.csv",
    header=True,
    inferSchema=True
)

df2 = df.coalesce(2)

print(df2.rdd.getNumPartitions())
df2.explain(True)