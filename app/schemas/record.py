from pydantic import BaseModel, field_validator
from datetime import date
from typing import Literal

class RecordCreate(BaseModel):
    amount: float
    type: Literal["income", "expense"]
    category: str
    date: date
    notes: str | None = None
    user_id: int

    @field_validator("amount")
    @classmethod
    def amount_positive(cls, v):
        if v <= 0:
            raise ValueError("Amount must be greater than 0")
        return v


class RecordResponse(BaseModel):
    id: int
    amount: float
    type: str
    category: str
    date: date
    notes: str | None
    user_id: int

    class Config:
        from_attributes = True