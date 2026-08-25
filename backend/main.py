import os
import logging
from fastapi import FastAPI, Depends, HTTPException, status, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from sqlalchemy.orm import Session
from typing import List, Optional

from backend.database import engine, Base, get_db
import backend.models as models
import backend.schemas as schemas
import backend.crud as crud

# Initialize DB tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Personal Finance Tracker API",
    description="RESTful API for tracking income, expenses, budgets, and savings insights.",
    version="1.0.0"
)

# Enable CORS for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize seed data on server startup
@app.on_event("startup")
def startup_event():
    db = next(get_db())
    crud.seed_demo_user(db)

# --- Authentication Endpoints ---
@app.post("/api/auth/register", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED)
def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing = crud.get_user_by_email(db, user.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_user(db, user)

@app.post("/api/auth/login", response_model=schemas.Token)
def login_user(credentials: schemas.UserLogin, db: Session = Depends(get_db)):
    user = crud.get_user_by_email(db, credentials.email)
    if not user or not crud.verify_password(credentials.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    return {
        "access_token": f"demo-token-{user.id}",
        "token_type": "bearer",
        "user": user
    }

@app.get("/api/users/profile", response_model=schemas.UserResponse)
def get_user_profile(user_id: int = 1, db: Session = Depends(get_db)):
    user = crud.get_user_by_id(db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.put("/api/users/profile", response_model=schemas.UserResponse)
def update_user_profile(
    user_update: schemas.UserUpdate,
    user_id: int = 1,
    db: Session = Depends(get_db)
):
    try:
        updated_user = crud.update_user(db, user_id=user_id, user_update=user_update)
        if not updated_user:
            raise HTTPException(status_code=404, detail="User not found")
        return updated_user
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

# --- Transaction Endpoints ---
@app.get("/api/transactions", response_model=List[schemas.TransactionResponse])
def read_transactions(
    user_id: int = 1,
    type: Optional[str] = Query(None, description="Filter by type: income or expense"),
    category: Optional[str] = Query(None, description="Filter by category"),
    search: Optional[str] = Query(None, description="Search transaction title"),
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return crud.get_transactions(db, user_id=user_id, type_filter=type, category_filter=category, search=search, limit=limit)

@app.post("/api/transactions", response_model=schemas.TransactionResponse, status_code=status.HTTP_201_CREATED)
def create_transaction(
    tx: schemas.TransactionCreate,
    user_id: int = 1,
    db: Session = Depends(get_db)
):
    return crud.create_transaction(db, user_id=user_id, tx=tx)

@app.put("/api/transactions/{tx_id}", response_model=schemas.TransactionResponse)
def update_transaction(
    tx_id: int,
    tx_update: schemas.TransactionUpdate,
    user_id: int = 1,
    db: Session = Depends(get_db)
):
    updated = crud.update_transaction(db, user_id=user_id, tx_id=tx_id, tx_update=tx_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return updated

@app.delete("/api/transactions/{tx_id}", status_code=status.HTTP_200_OK)
def delete_transaction(
    tx_id: int,
    user_id: int = 1,
    db: Session = Depends(get_db)
):
    success = crud.delete_transaction(db, user_id=user_id, tx_id=tx_id)
    if not success:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return {"message": "Transaction deleted successfully"}

# --- Budget Endpoints ---
@app.get("/api/budgets", response_model=List[schemas.BudgetResponse])
def read_budgets(
    user_id: int = 1,
    db: Session = Depends(get_db)
):
    return crud.get_budgets_with_spending(db, user_id=user_id)

@app.post("/api/budgets", response_model=schemas.BudgetBase, status_code=status.HTTP_201_CREATED)
def set_budget(
    budget: schemas.BudgetCreate,
    user_id: int = 1,
    db: Session = Depends(get_db)
):
    return crud.create_or_update_budget(db, user_id=user_id, budget=budget)

@app.delete("/api/budgets/{budget_id}", status_code=status.HTTP_200_OK)
def delete_budget(
    budget_id: int,
    user_id: int = 1,
    db: Session = Depends(get_db)
):
    success = crud.delete_budget(db, user_id=user_id, budget_id=budget_id)
    if not success:
        raise HTTPException(status_code=404, detail="Budget limit not found")
    return {"message": "Budget limit removed successfully"}

@app.delete("/api/database/reset", status_code=status.HTTP_200_OK)
def reset_database(
    user_id: int = 1,
    db: Session = Depends(get_db)
):
    db.query(models.Transaction).filter(models.Transaction.user_id == user_id).delete()
    db.query(models.Budget).filter(models.Budget.user_id == user_id).delete()
    db.commit()
    return {"message": "All transactions and budgets cleared successfully"}

# --- Financial Summary & Analytics Endpoint ---
@app.get("/api/summary", response_model=schemas.SummaryResponse)
def read_summary(
    user_id: int = 1,
    db: Session = Depends(get_db)
):
    return crud.get_financial_summary(db, user_id=user_id)

@app.get("/api/insights/ai-advisor")
def get_ai_advisor(
    user_id: int = 1,
    db: Session = Depends(get_db)
):
    return crud.get_ai_financial_insights(db, user_id=user_id)

# --- Mount Static Frontend Files ---
static_dir = os.path.join(os.path.dirname(__file__), "..", "static")
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

@app.get("/")
def serve_index():
    index_path = os.path.join(static_dir, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"message": "Personal Finance Tracker API is running. Visit /docs for OpenAPI documentation."}
