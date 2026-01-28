import pytest
import sys
import os
import json

# Add mock-server to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'mock-server'))

from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_check(client):
    rv = client.get('/api/health')
    assert rv.status_code == 200
    assert rv.json['status'] == 'healthy'

def test_get_customers_pagination(client):
    rv = client.get('/api/customers?page=1&limit=5')
    assert rv.status_code == 200
    data = rv.json
    assert len(data['data']) == 5
    assert data['page'] == 1
    assert data['limit'] == 5
    assert data['total'] > 0

def test_get_customer_detail(client):
    # Get first customer to find an ID
    rv = client.get('/api/customers?page=1&limit=1')
    customer_id = rv.json['data'][0]['customer_id']
    
    # Test Detail
    rv = client.get(f'/api/customers/{customer_id}')
    assert rv.status_code == 200
    assert rv.json['customer_id'] == customer_id

def test_customer_not_found(client):
    rv = client.get('/api/customers/NONEXISTENT')
    assert rv.status_code == 404
