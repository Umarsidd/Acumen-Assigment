# Backend Developer Technical Assessment

## Overview
A data pipeline with 3 Docker services:
1. **Flask API**: Mock customer data server (Port 5000)
2. **FastAPI**: Data ingestion pipeline (Port 8000)
3. **PostgreSQL**: Data storage (Port 5432)

## Prerequisites
- Docker Desktop
- Git

## Services
### Mock Server (Flask)
- Serves mock customer data from `data/customers.json`.
- Endpoints:
    - `GET /api/customers?page=1&limit=10`
    - `GET /api/customers/{id}`
    - `GET /api/health`

### Pipeline Service (FastAPI + dlt)
- Ingests data from Mock Server into PostgreSQL.
- Endpoints:
    - `POST /api/ingest`: Triggers data ingestion.
    - `GET /api/customers`: Lists customers from DB.
    - `GET /api/customers/{id}`: Gets single customer from DB.

## Running the Project
1. **Build and Start**:
   ```bash
   docker-compose up --build
   ```

2. **Test Ingestion**:
   ```bash
   curl -X POST http://localhost:8000/api/ingest
   ```

3. **Verify Data**:
   ```bash
   curl "http://localhost:8000/api/customers?page=1&limit=5"
   ```
