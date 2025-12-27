import asyncio
from datetime import datetime
from app.database import transactions_collection

async def process_transaction(transaction_id: str):
    await asyncio.sleep(30) 

    transactions_collection.update_one(
        {"transaction_id": transaction_id},
        {
            "$set": {
                "status": "PROCESSED",
                "processed_at": datetime.utcnow()
            }
        }
    )
