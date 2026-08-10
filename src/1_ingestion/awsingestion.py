import boto3
import json
import time
from datetime import datetime

# Initialize the standard S3 client
s3 = boto3.client('s3')

# ⚠️ CHANGE THIS to your exact AWS S3 Bucket name
bucket_name = 'shourya-raw-data' 

# ==========================================
# 1. BATCH INGESTION: Upload CSV to S3
# ==========================================
def upload_batch_data():
    s3.upload_file('historical_stock_data.csv', bucket_name, 'batch/historical_stock_data.csv')
    print("Batch data successfully uploaded to S3!")

# ==========================================
# 2. STREAMING INGESTION: Stream JSON to S3
# ==========================================
def stream_stock_data_to_s3(live_data):
    # Create a unique timestamped filename inside the /streaming/ folder
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    file_key = f"streaming/stock_record_{timestamp}.json"
    
    # Save JSON object directly to S3 (No Kinesis needed!)
    s3.put_object(
        Bucket=bucket_name,
        Key=file_key,
        Body=json.dumps(live_data) + '\n',
        ContentType='application/json'
    )
    print(f"Streamed record successfully to S3 -> {file_key}")

# --- Execute Batch Upload ---
upload_batch_data()

# --- Simulate Live Stream (Generates 5 streaming JSON records in real time) ---
print("\n--- Starting Live Stock Streaming to S3 ---")
sample_tickers = ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA"]

for i in range(5):
    live_stock_data = {
        "ticker": sample_tickers[i],
        "price": round(150.00 + (i * 2.5), 2),
        "timestamp": datetime.now().isoformat()
    }
    stream_stock_data_to_s3(live_stock_data)
    time.sleep(1) # Waits 1 second between records to simulate real-time ingestion
