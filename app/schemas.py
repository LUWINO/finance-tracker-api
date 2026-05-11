from pydantic import BaseModel
from datetime import datetime

class ExpenseCreate(BaseModel):
    amount: float
    description: str
    category: str
    date: datetime

class ExpenseResponse(ExpenseCreate):
    id: int

    class Config:
        from_attributes = True