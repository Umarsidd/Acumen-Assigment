import requests
import time
import sys

def check_endpoint(name, url, method='GET', expected_status=200):
    print(f"Checking {name} ({url})...", end=' ')
    try:
        if method == 'GET':
            response = requests.get(url)
        elif method == 'POST':
            response = requests.post(url)
        
        if response.status_code == expected_status:
            print("✅ PASSED")
            return True
        else:
            print(f"❌ FAILED (Status: {response.status_code})")
            print(response.text[:200])
            return False
    except Exception as e:
        print(f"❌ FAILED (Error: {e})")
        return False

def main():
    print("Starting Verification...")
    
    # Check Flask
    flask_ok = check_endpoint("Flask Health", "http://127.0.0.1:5000/api/health")
    if not flask_ok:
        print("⚠️  Mock Server not reachable. Is Docker running? (Or run 'python mock-server/app.py' locally)")
        # We don't exit here anymore to allow checking other services if they are running differently
    
    flask_list_ok = check_endpoint("Flask List Customers", "http://127.0.0.1:5000/api/customers?page=1&limit=5")

    # Check Ingestion
    ingest_ok = check_endpoint("Trigger Ingestion", "http://127.0.0.1:8000/api/ingest", method='POST')
    
    if ingest_ok:
        print("Waiting 2 seconds for ingestion...", end=' ')
        time.sleep(2)
        print("Done.")
        
        # Check FastAPI Data
        check_endpoint("FastAPI List Customers", "http://127.0.0.1:8000/api/customers?page=1&limit=5")
    
    print("\nVerification Complete.")

if __name__ == "__main__":
    main()
