from pyspark.sql import SparkSession
# ==========================================
# 1. Snowflake Connection Credentials (Serverless Fix)
# ==========================================
sf_options = {
  "host": "TKMAZJY-DM78032.snowflakecomputing.com",  # Changed from sfUrl to host
  "sfUser": "SHOURYAREDDY",
  "sfPassword": "SNOWFLAKE_PASSWORD",
  "sfDatabase": "stock_market_db",
  "sfSchema": "gold_layer",
  "sfWarehouse": "compute_wh"
}

# ==========================================
# 2. Read the Analytics-Ready Data from Databricks
# ==========================================
print("Loading Gold layer data from Databricks...")
gold_df = spark.read.table("default.analytics_ready_data")

# ==========================================
# 3. Write Data Directly into Snowflake
# ==========================================
print("Pushing data to Snowflake...")

gold_df.write \
  .format("snowflake") \
  .options(**sf_options) \
  .option("dbtable", "stock_analytics_final") \
  .mode("overwrite") \
  .save()

print("Success! Gold data has been successfully loaded into Snowflake.")
