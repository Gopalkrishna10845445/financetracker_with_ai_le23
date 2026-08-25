from sqlalchemy.orm import Session
from sqlalchemy import func, extract
from decimal import Decimal
from datetime import date, datetime
from typing import List, Optional, Dict
import bcrypt

from backend.models import User, Transaction, Budget, TransactionType
from backend.schemas import UserCreate, UserUpdate, TransactionCreate, TransactionUpdate, BudgetCreate, BudgetUpdate

# --- User Auth CRUD ---
def hash_password(password: str) -> str:
    pwd_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(pwd_bytes, salt).decode('utf-8')

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

def get_user_by_email(db: Session, email: str) -> Optional[User]:
    return db.query(User).filter(User.email == email).first()

def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    return db.query(User).filter(User.id == user_id).first()

def create_user(db: Session, user_data: UserCreate) -> User:
    hashed_pwd = hash_password(user_data.password)
    db_user = User(
        name=user_data.name,
        email=user_data.email,
        password_hash=hashed_pwd
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, user_id: int, user_update: UserUpdate) -> Optional[User]:
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        return None

    if user_update.email and user_update.email != db_user.email:
        existing = db.query(User).filter(User.email == user_update.email, User.id != user_id).first()
        if existing:
            raise ValueError("Email is already registered by another account")
        db_user.email = user_update.email

    if user_update.name:
        db_user.name = user_update.name

    db.commit()
    db.refresh(db_user)
    return db_user

def seed_demo_user(db: Session) -> User:
    """Ensure at least one demo user account exists for testing without populating fake transactions."""
    demo_user = db.query(User).first()
    if not demo_user:
        hashed_pwd = hash_password("demo123")
        demo_user = User(
            email="demo@financetracker.com",
            name="Alex Morgan",
            password_hash=hashed_pwd
        )
        db.add(demo_user)
        db.commit()
        db.refresh(demo_user)
    
    return demo_user

# --- Transaction CRUD ---
def get_transactions(
    db: Session, 
    user_id: int, 
    type_filter: Optional[str] = None, 
    category_filter: Optional[str] = None,
    search: Optional[str] = None,
    limit: int = 100
) -> List[Transaction]:
    query = db.query(Transaction).filter(Transaction.user_id == user_id)
    
    if type_filter and type_filter in ["income", "expense"]:
        query = query.filter(Transaction.type == type_filter)
    if category_filter:
        query = query.filter(Transaction.category == category_filter)
    if search:
        query = query.filter(Transaction.title.ilike(f"%{search}%"))

    return query.order_by(Transaction.date.desc(), Transaction.id.desc()).limit(limit).all()

def create_transaction(db: Session, user_id: int, tx: TransactionCreate) -> Transaction:
    db_tx = Transaction(
        user_id=user_id,
        title=tx.title,
        amount=tx.amount,
        type=tx.type,
        category=tx.category,
        date=tx.date,
        notes=tx.notes
    )
    db.add(db_tx)
    db.commit()
    db.refresh(db_tx)
    return db_tx

def update_transaction(db: Session, user_id: int, tx_id: int, tx_update: TransactionUpdate) -> Optional[Transaction]:
    db_tx = db.query(Transaction).filter(Transaction.id == tx_id, Transaction.user_id == user_id).first()
    if not db_tx:
        return None

    update_data = tx_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_tx, field, value)

    db.commit()
    db.refresh(db_tx)
    return db_tx

def delete_transaction(db: Session, user_id: int, tx_id: int) -> bool:
    db_tx = db.query(Transaction).filter(Transaction.id == tx_id, Transaction.user_id == user_id).first()
    if not db_tx:
        return False
    db.delete(db_tx)
    db.commit()
    return True

# --- Budget CRUD & Calculations ---
def get_budgets_with_spending(db: Session, user_id: int) -> List[Dict]:
    budgets = db.query(Budget).filter(Budget.user_id == user_id).all()
    
    current_year = datetime.now().year
    current_month = datetime.now().month

    # Get monthly spending by category for current month
    spending_query = db.query(
        Transaction.category,
        func.sum(Transaction.amount).label("total_spent")
    ).filter(
        Transaction.user_id == user_id,
        Transaction.type == TransactionType.EXPENSE,
        extract('year', Transaction.date) == current_year,
        extract('month', Transaction.date) == current_month
    ).group_by(Transaction.category).all()

    spending_map = {row.category: Decimal(str(row.total_spent or 0)) for row in spending_query}

    results = []
    for b in budgets:
        spent = spending_map.get(b.category, Decimal("0.00"))
        limit = Decimal(str(b.monthly_limit))
        percentage = round((float(spent) / float(limit)) * 100, 1) if limit > 0 else 0.0

        results.append({
            "id": b.id,
            "user_id": b.user_id,
            "category": b.category,
            "monthly_limit": limit,
            "spent": spent,
            "percentage": percentage,
            "created_at": b.created_at
        })
    return results

def create_or_update_budget(db: Session, user_id: int, budget: BudgetCreate) -> Budget:
    db_budget = db.query(Budget).filter(Budget.user_id == user_id, Budget.category == budget.category).first()
    if db_budget:
        db_budget.monthly_limit = budget.monthly_limit
    else:
        db_budget = Budget(
            user_id=user_id,
            category=budget.category,
            monthly_limit=budget.monthly_limit
        )
        db.add(db_budget)
    db.commit()
    db.refresh(db_budget)
    return db_budget

def delete_budget(db: Session, user_id: int, budget_id: int) -> bool:
    b = db.query(Budget).filter(Budget.id == budget_id, Budget.user_id == user_id).first()
    if not b:
        return False
    db.delete(b)
    db.commit()
    return True

# --- Financial Summary & Analytics ---
def get_financial_summary(db: Session, user_id: int) -> Dict:
    txs = db.query(Transaction).filter(Transaction.user_id == user_id).all()
    
    total_income = Decimal("0.00")
    total_expense = Decimal("0.00")
    
    expense_cat_totals: Dict[str, Decimal] = {}
    income_cat_totals: Dict[str, Decimal] = {}

    for tx in txs:
        amt = Decimal(str(tx.amount))
        if tx.type == TransactionType.INCOME:
            total_income += amt
            income_cat_totals[tx.category] = income_cat_totals.get(tx.category, Decimal("0.00")) + amt
        else:
            total_expense += amt
            expense_cat_totals[tx.category] = expense_cat_totals.get(tx.category, Decimal("0.00")) + amt

    net_balance = total_income - total_expense

    expense_summary = [
        {
            "category": cat,
            "amount": amt,
            "percentage": round((float(amt) / float(total_expense)) * 100, 1) if total_expense > 0 else 0.0
        }
        for cat, amt in sorted(expense_cat_totals.items(), key=lambda x: x[1], reverse=True)
    ]

    income_summary = [
        {
            "category": cat,
            "amount": amt,
            "percentage": round((float(amt) / float(total_income)) * 100, 1) if total_income > 0 else 0.0
        }
        for cat, amt in sorted(income_cat_totals.items(), key=lambda x: x[1], reverse=True)
    ]

    budgets_perf = get_budgets_with_spending(db, user_id)

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "net_balance": net_balance,
        "expense_by_category": expense_summary,
        "income_by_category": income_summary,
        "budget_performance": budgets_perf
    }

def get_ai_financial_insights(db: Session, user_id: int) -> Dict:
    """Analyze user spending & budgets to generate AI-driven smart financial recommendations."""
    summary = get_financial_summary(db, user_id)
    income = float(summary["total_income"])
    expense = float(summary["total_expense"])
    balance = float(summary["net_balance"])
    expenses_by_cat = summary["expense_by_category"]
    budgets = summary["budget_performance"]

    insights = []
    health_score = 100
    status_level = "Excellent"

    if income == 0 and expense == 0:
        return {
            "health_score": 100,
            "status_level": "Fresh Account",
            "savings_rate": 0.0,
            "recommendations": ["Welcome! Start logging your daily income and expenses to unlock AI insights."]
        }

    # 1. Savings Rate Analysis
    savings_rate = round(((income - expense) / income) * 100, 1) if income > 0 else 0.0
    if savings_rate >= 30:
        insights.append(f"💡 Excellent savings rate of {savings_rate}%! You are exceeding the 50/30/20 financial rule.")
    elif savings_rate >= 10:
        insights.append(f"📈 Moderate savings rate of {savings_rate}%. Aim to increase savings toward 20% of net income.")
        health_score -= 15
    elif savings_rate < 0:
        insights.append(f"⚠️ Deficit Warning: Expenses exceed total income by ${abs(balance):.2f}. Immediate budget adjustment recommended.")
        health_score -= 40

    # 2. Top Spending Category Analysis
    if expenses_by_cat:
        top_cat = expenses_by_cat[0]
        insights.append(f"📊 Top Outflow: '{top_cat['category']}' represents {top_cat['percentage']}% of your total monthly expenses.")

    # 3. Budget Exceeded Alerts
    over_budget_cats = [b["category"] for b in budgets if b["percentage"] >= 100]
    near_limit_cats = [b["category"] for b in budgets if 80 <= b["percentage"] < 100]

    if over_budget_cats:
        insights.append(f"🚨 Limit Exceeded: You have exceeded monthly budget limits in: {', '.join(over_budget_cats)}.")
        health_score -= 25
    elif near_limit_cats:
        insights.append(f"⚡ Caution: Spending is near limit (80%+) for: {', '.join(near_limit_cats)}.")
        health_score -= 10

    # Status level rating
    if health_score >= 85:
        status_level = "Optimal"
    elif health_score >= 65:
        status_level = "Good"
    elif health_score >= 45:
        status_level = "Needs Attention"
    else:
        status_level = "Critical Action Required"

    return {
        "health_score": max(health_score, 10),
        "status_level": status_level,
        "savings_rate": max(savings_rate, 0.0),
        "recommendations": insights
    }
