from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models.record import Record
from app.services.auth import require_role

router = APIRouter()

# 🔹 GET DASHBOARD SUMMARY
@router.get("/dashboard/summary")
def dashboard_summary(
    db: Session = Depends(get_db),
    role: str = Depends(require_role(["admin", "analyst", "viewer"]))
):
    # Total income
    total_income = db.query(func.sum(Record.amount))\
        .filter(Record.type == "income", Record.is_active == True).scalar() or 0
    # Total expense
    total_expense = db.query(func.sum(Record.amount))\
        .filter(Record.type == "expense", Record.is_active == True).scalar() or 0
    # Balance
    balance = total_income - total_expense

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": balance
    }


# 🔹 CATEGORY BREAKDOWN
@router.get("/dashboard/category-breakdown")
def category_breakdown(
    db: Session = Depends(get_db),
    role: str = Depends(require_role(["admin", "analyst"]))
):
    results = db.query(Record.category, func.sum(Record.amount).label("total"))\
                .group_by(Record.category).all()
    breakdown = [{"category": r[0], "total": r[1]} for r in results]

    return {"breakdown": breakdown}


# 🔹 RECENT TRANSACTIONS
@router.get("/dashboard/recent")
def recent_transactions(
    db: Session = Depends(get_db),
    role: str = Depends(require_role(["admin", "analyst", "viewer"])),
    limit: int = 5
):
    records = db.query(Record).order_by(Record.date.desc()).limit(limit).all()
    return {"recent_records": records}