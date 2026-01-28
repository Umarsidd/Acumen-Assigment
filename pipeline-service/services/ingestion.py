import dlt
import requests
import os

FLASK_API_URL = os.getenv("FLASK_API_URL", "http://mock-server:5000/api/customers")

@dlt.resource(name="customers", write_disposition="merge", primary_key="customer_id")
def flask_customer_source():
    """
    Yields customer data from Flask API in pages.
    """
    page = 1
    limit = 10
    while True:
        try:
            response = requests.get(f"{FLASK_API_URL}?page={page}&limit={limit}")
            response.raise_for_status()
            data = response.json()
            
            records = data.get("data", [])
            if not records:
                break
            
            yield records
            
            # Check pagination info to see if we reached the end
            total = data.get("total", 0)
            current_count = (page - 1) * limit + len(records)
            if current_count >= total:
                break
                
            page += 1
        except requests.exceptions.RequestException as e:
            print(f"Error fetching data: {e}")
            break

def run_ingestion():
    """
    Runs the dlt pipeline to ingest data into Postgres.
    """
    # Configure the pipeline
    # The database connection string is usually passed via environment variables
    # or dlt secrets. We will assume DATABASE_URL is set and map it.
    # dlt expects distinct connection params or a connection string.
    # We can pass the full connection string as credentials.
    
    db_url = os.getenv("DATABASE_URL", "postgresql://postgres:password@localhost:5432/customer_db")
    
    pipeline = dlt.pipeline(
        pipeline_name="customer_ingestion",
        destination="postgres",
        dataset_name="public", # public schema
        credentials=db_url
    )
    
    load_info = pipeline.run(flask_customer_source())
    return load_info
