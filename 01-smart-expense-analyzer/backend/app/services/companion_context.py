
from datetime import date
from sqlalchemy.orm import Session

from app.services.analytics import (
    get_spending_by_category,
    get_highest_spending_category,
    get_daily_spending,
    get_weekly_spending,
    get_monthly_spending
)


def get_companion_context(db: Session):
    today = date.today()

    spending_by_category = get_spending_by_category(db)
    highest_category = get_highest_spending_category(db)

    daily = get_daily_spending(db, today)
    weekly = get_weekly_spending(db, today)
    monthly = get_monthly_spending(db, today)

    context = {
        "date": str(today),

        "all_time_spending_by_category": {
            category: float(amount)
            for category, amount in spending_by_category.items()
        },

        "highest_spending_category": (
            {
                "category": highest_category["category"],
                "amount": float(highest_category["amount"])
            }
            if highest_category else None
        ),

        "today_spending": float(daily["total_spending"]),
        "this_week_spending": float(weekly["total_spending"]),
        "this_month_spending": float(monthly["total_spending"])
    }

    return context
