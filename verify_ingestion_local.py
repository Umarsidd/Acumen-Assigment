import sys
import os
import dlt

# Add project root to path to import from pipeline-service
sys.path.append(os.path.join(os.getcwd(), 'pipeline-service'))

from services.ingestion import flask_customer_source

def verify_ingestion():
    print("Starting Local Ingestion Verification (using DuckDB)...")
    
    # Configure pipeline to use DuckDB (local file) instead of Postgres
    # This proves the logic works without requiring the Docker Postgres container
    pipeline = dlt.pipeline(
        pipeline_name="local_verification",
        destination="duckdb",
        dataset_name="public"
    )
    
    # Run the pipeline
    try:
        # We need the Flask Mock Server running for this.
        # Assuming it is running from previous step (localhost:5000)
        # We might need to map the URL if it differs, but ingestion.py uses FLASK_API_URL env
        
        os.environ['FLASK_API_URL'] = 'http://127.0.0.1:5000/api/customers'
        
        info = pipeline.run(flask_customer_source())
        print(info)
        print("✅ Ingestion Logic Verified Successfully!")
        return True
    except Exception as e:
        print(f"❌ Ingestion Failed: {e}")
        return False

if __name__ == "__main__":
    success = verify_ingestion()
    if not success:
        sys.exit(1)
