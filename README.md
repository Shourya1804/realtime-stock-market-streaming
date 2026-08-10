# Real-Time Stock Market Streaming Data Pipeline

## Project Overview
An end-to-end data engineering pipeline that ingests, processes, and transforms stock market data using a Medallion Architecture (Bronze, Silver, Gold).

## Architecture
* **Ingestion:** AWS S3 (Batch) and AWS Kinesis / S3 Streaming (Real-time JSON).
* **Processing:** Databricks (PySpark) for data validation, cleaning, and Parquet conversion.
* **Transformations:** PySpark aggregations for analytics-ready datasets.
* **Data Warehouse:** Snowflake (Target).

## Repository Structure
* `src/1_ingestion/`: Python scripts for AWS S3/Kinesis data streaming.
* `src/2_processing/`: Databricks notebooks for Bronze to Silver layer processing.
* `src/3_transformations/`: Databricks notebooks for Silver to Gold aggregations.
* `data/`: Sample raw datasets.
