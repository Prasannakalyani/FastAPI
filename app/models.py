from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TransactionWebhook(BaseModel):
    transaction_id: str
    source_account: str
    destination_account: str
    amount: float
    currency: str
