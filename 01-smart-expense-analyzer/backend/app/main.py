from fastapi import FastAPI, Depends, HTTPException
from app.schemas.expense import ExpenseCreate, ExpenseUpdate
from sqlalchemy.orm import Session
from app.database.dependencies import get_db
from app.models.expense import Expense
from app.models.category import Category
from app.schemas.category import CategoryCreate
from sqlalchemy.exc import IntegrityError
from datetime import date
from app.services.category_suggestions import suggest_category
from app.api.companion import router as companion_router
from app.services.analytics import (
    get_spending_by_category,
    get_highest_spending_category,
    get_daily_spending,
    get_weekly_spending,
    get_monthly_spending
)

app = FastAPI(
    title="Kiah SmartSpend API",
    description="Backend API for tracking and analyzing personal expenses.",
    version="1.0.0",
)

app.include_router(companion_router)

@app.get("/")
def root():
    return {"message": "welcome to Kiah SmartSpend!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/api/expenses")
def get_expenses(db: Session = Depends(get_db)):
    expenses = db.query(Expense).all()
    return expenses

@app.get("/api/categories")
def get_categories(db: Session = Depends(get_db)):
    categories = db.query(Category).all()
    return categories

@app.post("/api/expenses")
def create_expense(
    expense: ExpenseCreate,
    db: Session = Depends(get_db)
):
    new_expense = Expense(
        description=expense.description,
        amount=expense.amount,
        category_id=expense.category_id,
        date=expense.date
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return new_expense

@app.put("/api/expenses/{expense_id}")
def update_expense(
    expense_id: int,
    expense: ExpenseUpdate,
    db: Session = Depends(get_db)
):
    existing_expense = db.query(Expense).filter(
        Expense.id == expense_id
    ).first()

    if existing_expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    existing_expense.description = expense.description
    existing_expense.amount = expense.amount
    existing_expense.category_id = expense.category_id
    existing_expense.date = expense.date

    db.commit()
    db.refresh(existing_expense)

    return existing_expense

@app.delete("/api/expenses/{expense_id}")
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):
    existing_expense = db.query(Expense).filter(
        Expense.id == expense_id
    ).first()

    if existing_expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    db.delete(existing_expense)
    db.commit()

    return {"message": "Expense deleted successfully"}

@app.post("/api/categories")
def create_category(
    category: CategoryCreate,
    db: Session = Depends(get_db)
):
    new_category = Category(
        name=category.name,
        parent_id=category.parent_id
    )

    db.add(new_category)

    try:
        db.commit()
        db.refresh(new_category)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Category already exists"
        )

    return new_category

@app.get("/api/analytics/categories")
def spending_by_category(db: Session = Depends(get_db)):
    spending = get_spending_by_category(db)
    return spending

@app.get("/api/analytics/highest-category")
def highest_spending_category(db: Session = Depends(get_db)):
    return get_highest_spending_category(db)

@app.get("/api/analytics/daily-spending")
def daily_spending(target_date: date, db: Session = Depends(get_db)):
    return get_daily_spending(db, target_date)

@app.get("/api/analytics/weekly-spending")
def weekly_spending(target_date: date, db: Session = Depends(get_db)):
    return get_weekly_spending(db, target_date)

@app.get("/api/analytics/monthly-spending")
def monthly_spending(target_date: date, db: Session = Depends(get_db)):
    return get_monthly_spending(db, target_date)


@app.get("/api/categories/suggest")
def category_suggestion(description: str):
    suggested_category = suggest_category(description)

    return {
        "suggested_category": suggested_category
    }