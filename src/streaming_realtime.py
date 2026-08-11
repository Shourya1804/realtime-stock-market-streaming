from pyspark.sql.types import StructType, StructField, StringType, DoubleType
from pyspark.sql.functions import col, to_timestamp

# 1. Define the Schema
stream_schema = StructType([
    StructField("event_id", StringType(), True),
    StructField("ticker", StringType(), True),
    StructField("price", DoubleType(), True),
    StructField("event_timestamp", StringType(), True)
])

# 2. Read Stream from S3 using Auto Loader
streaming_df = spark.readStream \
    .format("cloudFiles") \
    .option("cloudFiles.format", "json") \
    .schema(stream_schema) \
    .load("s3://shourya-raw-data/streaming_raw/")

# 3. Snowflake Connection Parameters
sf_options = {
    "host": "TKMAZJY-DM78032.snowflakecomputing.com",
    "sfUser": "SHOURYAREDDY",
    "sfPassword": "Bentenoo7@1234",
    "sfDatabase": "stock_market_db",
    "sfSchema": "gold_layer",
    "sfWarehouse": "compute_wh"
}

# 4. Micro-batch Writer Function
def write_to_snowflake(df, epoch_id):
    processed_df = df.withColumn("event_timestamp", to_timestamp(col("event_timestamp")))
    processed_df.write \
        .format("snowflake") \
        .options(**sf_options) \
        .option("dbtable", "realtime_stock_prices") \
        .mode("append") \
        .save()

# 5. Execute Stream
query = streaming_df.writeStream \
    .foreachBatch(write_to_snowflake) \
    .option("checkpointLocation", "s3://shourya-raw-data/checkpoints/realtime_stocks") \
    .trigger(availableNow=True) \
    .start()

query.awaitTermination()
