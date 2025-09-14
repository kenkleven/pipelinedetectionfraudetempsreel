from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col
from pyspark.sql.types import StructType, FloatType, IntegerType

spark = SparkSession.builder.appName("FraudSpark").getOrCreate()

schema = StructType()
for i in range(1,29):
    schema.add(f"V{i}", FloatType(), True)
schema.add("Time", FloatType(), True)
schema.add("Amount", FloatType(), True)
schema.add("Class", IntegerType(), True)

df = spark.readStream.format("kafka") \
    .option("kafka.bootstrap.servers", "kafka:9092") \
    .option("subscribe", "transactions") \
    .option("startingOffsets", "earliest") \
    .load()

df_parsed = df.selectExpr("CAST(value AS STRING) as json")\
    .select(from_json("json", schema).alias("data"))\
    .select("data.*")

df_parsed.writeStream.format("parquet")\
    .option("path","transactions.db")\
    .option("checkpointLocation","checkpoint/")\
    .start()\
    .awaitTermination()
