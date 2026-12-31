from sqlalchemy.orm import Session
from app.models.expense import Expense
from app.models.category import Category
from datetime import date, timedelta

def get_spending_by_category(db: Session):
    expenses = db.query(Expense).all()
    
    spending = {}
    
    for expense in expenses:
        category = db.query(Category).filter(Category.id == expense.category_id).first()
        
        category_name = category.name
        
        if category_name not in spending:
            spending[category_name] = 0
            
        spending[category_name] += expense.amount
        
    return spending

def get_highest_spending_category(db: Session):
    spending = get_spending_by_category(db)

    if not spending:
        return None

    highest_category = max(spending, key=spending.get)

    return {
        "category": highest_category,
        "amount": spending[highest_category]
    }
    
def get_daily_spending(db: Session, target_date: date):
    expenses = db.query(Expense).filter(
        Expense.date == target_date
    ).all()

    total = sum(expense.amount for expense in expenses)

    return {
        "date": target_date,
        "total_spending": total
    }
    
def get_weekly_spending(db: Session, target_date: date):
    # Find Monday of the selected week
    week_start = target_date - timedelta(days=target_date.weekday())

    # Find Sunday of the selected week
    week_end = week_start + timedelta(days=6)

    expenses = db.query(Expense).filter(
        Expense.date >= week_start,
        Expense.date <= week_end
    ).all()

    total = sum(expense.amount for expense in expenses)

    return {
        "week_start": week_start,
        "week_end": week_end,
        "total_spending": total
    }
    

def get_monthly_spending(db: Session, target_date: date):
    # First day of the selected month
    month_start = target_date.replace(day=1)

    # First day of the next month
    if target_date.month == 12:
        next_month = target_date.replace(
            year=target_date.year + 1,
            month=1,
            day=1
        )
    else:
        next_month = target_date.replace(
            month=target_date.month + 1,
            day=1
        )

    # Last day of the selected month
    month_end = next_month - timedelta(days=1)

    expenses = db.query(Expense).filter(
        Expense.date >= month_start,
        Expense.date <= month_end
    ).all()

    total = sum(expense.amount for expense in expenses)

    return {
        "month_start": month_start,
        "month_end": month_end,
        "total_spending": total
    }