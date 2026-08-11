from pyspark.sql.types import StructType, StructField, StringType, DoubleType
from pyspark.sql.functions import col, to_timestamp

# ==========================================
# 1. Define the Incoming Schema
# ==========================================
stream_schema = StructType([
    StructField("event_id", StringType(), True),
    StructField("ticker", StringType(), True),
    StructField("price", DoubleType(), True),
    StructField("event_timestamp", StringType(), True)
])

# ==========================================
# 2. Read Stream using Databricks Auto Loader
# (Authentication is securely handled by Unity Catalog)
# ==========================================
streaming_df = spark.readStream \
    .format("cloudFiles") \
    .option("cloudFiles.format", "json") \
    .schema(stream_schema) \
    .load("s3://shourya-raw-data/streaming_raw/")

# ==========================================
# 3. Snowflake Credentials
# ==========================================
sf_options = {
    "host": "TKMAZJY-DM78032.snowflakecomputing.com",
    "sfUser": "SHOURYAREDDY",
    "sfPassword": "",
    "sfDatabase": "stock_market_db",
    "sfSchema": "gold_layer",
    "sfWarehouse": "compute_wh"
}

# ==========================================
# 4. Write Micro-Batches to Snowflake
# ==========================================
def write_to_snowflake(df, epoch_id):
    # Convert string timestamp to proper Snowflake timestamp type
    processed_df = df.withColumn("event_timestamp", to_timestamp(col("event_timestamp")))
    
    # Push the micro-batch to Snowflake
    processed_df.write \
        .format("snowflake") \
        .options(**sf_options) \
        .option("dbtable", "realtime_stock_prices") \
        .mode("append") \
        .save()

print("Starting continuous stream to Snowflake...")

print("Processing available streaming data to Snowflake...")

# Start the stream using the Serverless-supported AvailableNow trigger
# and safely route checkpoints to your Unity Catalog-governed S3 bucket
query = streaming_df.writeStream \
    .foreachBatch(write_to_snowflake) \
    .option("checkpointLocation", "s3://shourya-raw-data/checkpoints/realtime_stocks") \
    .trigger(availableNow=True) \
    .start()

# Await termination ensures the cell finishes cleanly after processing the current batch
query.awaitTermination()