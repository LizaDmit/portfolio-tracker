from datetime import date
from pydantic import BaseModel, Field

class TransactionIn(BaseModel):
    instrument_id: int
    trade_date: date
    side: str["BUY", "SELL"]
    quantity: int = Field(gt=0)
    price: int = Field(gt=0)
    fee: int = Field(ge=0)