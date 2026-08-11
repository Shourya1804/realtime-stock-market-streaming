import boto3
import json
import time
import random
from datetime import datetime
import uuid

# Initialize AWS S3 client (Ensure your AWS CLI is configured locally)
s3_client = boto3.client('s3')
bucket_name = 'shourya-raw-data'
folder_name = 'streaming_raw'

tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'JPM']

print(f"Starting real-time stream to s3://{bucket_name}/{folder_name}/...")
print("Press Ctrl+C to stop.")

try:
    while True:
        # 1. Generate fake real-time data
        record = {
            "event_id": str(uuid.uuid4()),
            "ticker": random.choice(tickers),
            "price": round(random.uniform(100.0, 500.0), 2),
            "event_timestamp": datetime.utcnow().isoformat()
        }
        
        # 2. Convert dictionary to JSON string
        json_data = json.dumps(record)
        
        # 3. Create a unique filename based on the current time
        file_name = f"{folder_name}/stock_{int(time.time())}_{record['ticker']}.json"
        
        # 4. Upload directly to S3 without saving a local file
        s3_client.put_object(
            Bucket=bucket_name,
            Key=file_name,
            Body=json_data
        )
        
        print(f"Uploaded: {file_name} | Price: ${record['price']}")
        
        # Wait 3 seconds before sending the next record
        time.sleep(3)
        
except KeyboardInterrupt:
    print("\nStreaming stopped by user.")