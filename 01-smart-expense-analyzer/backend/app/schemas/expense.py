from pydantic import BaseModel, Field
from decimal import Decimal
from datetime import date


class ExpenseCreate(BaseModel):
    description: str
    amount: Decimal = Field(gt=0)
    category_id: int
    date: date
    
class ExpenseUpdate(BaseModel):
    description: str
    amount: Decimal = Field(gt=0)
    category_id: int
    date: date