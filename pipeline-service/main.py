from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db, engine
from models.customer import Customer, Base
from services.ingestion import run_ingestion
from typing import Optional

# Create tables if they don't exist (though dlt usually handles this, we might want to ensure it for empty state)
# Actually, dlt handles migration. We should probably accept that dlt manages the schema.
# But for the GET endpoints to work before ingestion (returning empty), we might want to create tables.
# However, dlt might evolve the schema. Let's rely on dlt for 'customers' table creation.
# Or we can just call create_all to be safe.
Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/api/ingest")
def ingest_data():
    try:
        load_info = run_ingestion()
        # dlt load_info has package info.
        # We can just return success for now or parse load_info.
        print(load_info)
        return {"status": "success", "message": "Data ingestion triggered successfully", "details": str(load_info)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/customers")
def list_customers(page: int = 1, limit: int = 10, db: Session = Depends(get_db)):
    offset = (page - 1) * limit
    customers = db.query(Customer).offset(offset).limit(limit).all()
    # Also get total count
    total = db.query(Customer).count()
    return {
        "data": customers,
        "page": page,
        "limit": limit,
        "total": total
    }

@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str, db: Session = Depends(get_db)):
    customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer
