# import os
# import sys
#
# # Automatically tells Spark to use your exact active Anaconda environment's Python
# os.environ['PYSPARK_PYTHON'] = sys.executable
# os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable
#
# # Tell PySpark to look into the unzipped site-packages directory directly
# # (This bypasses the broken internal zip file pathing on Windows)
# os.environ['SPARK_HOME'] = r"C:\Users\Shehan\anaconda3\envs\Pyspark\Lib\site-packages\pyspark"

from pyspark.sql import SparkSession
from pyspark.sql.functions import broadcast

spark = SparkSession.builder \
    .appName("month2_week1_day3") \
    .getOrCreate()

orders = spark.createDataFrame([
    (1, 100),
    (2, 200),
    (3, 300)
], ["customer_id", "amount"])

customers = spark.createDataFrame([
    (1, "Alice"),
    (2, "Bob"),
    (3, "Charlie")
], ["customer_id", "name"])



broadcast_joined = orders.join(
    broadcast(customers),
    "customer_id"
)

broadcast_joined.explain(True)

broadcast_joined.show()

