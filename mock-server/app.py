from flask import Flask, jsonify, request, abort
import json
import os

app = Flask(__name__)

# Load data
DATA_FILE = os.path.join(os.path.dirname(__file__), 'data', 'customers.json')
customers_data = []

def load_data():
    global customers_data
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            customers_data = json.load(f)
    print(f"Loaded {len(customers_data)} customers.")

load_data()

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

@app.route('/api/customers', methods=['GET'])
def get_customers():
    page = int(request.args.get('page', 1))
    limit = int(request.args.get('limit', 10))
    
    start_index = (page - 1) * limit
    end_index = start_index + limit
    
    paginated_data = customers_data[start_index:end_index]
    
    return jsonify({
        "data": paginated_data,
        "total": len(customers_data),
        "page": page,
        "limit": limit
    })

@app.route('/api/customers/<customer_id>', methods=['GET'])
def get_customer(customer_id):
    customer = next((c for c in customers_data if c['customer_id'] == customer_id), None)
    if not customer:
        abort(404, description="Customer not found")
    return jsonify(customer)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
