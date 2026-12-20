from typing import Literal
from datetime import date
from pydantic import BaseModel, Field

class TransactionIn(BaseModel):
    instrument_id: int
    trade_date: date
    side: Literal["BUY", "SELL"]
    quantity: int = Field(gt=0)
    price: float = Field(gt=0)
    fee: float = Field(ge=0)