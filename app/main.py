from fastapi import FastAPI, BackgroundTasks, HTTPException
from datetime import datetime
from app.database import transactions_collection
from app.models import TransactionWebhook
from app.processor import process_transaction

app = FastAPI()

@app.get("/")
async def health_check():
    return {
        "status": "HEALTHY",
        "current_time": datetime.utcnow().isoformat() + "Z"
    }


@app.post("/v1/webhooks/transactions", status_code=202)
async def receive_transaction(
    payload: TransactionWebhook,
    background_tasks: BackgroundTasks
):
    existing = transactions_collection.find_one(
        {"transaction_id": payload.transaction_id}
    )

    if existing:
        
        return

    transaction_data = payload.dict()
    transaction_data.update({
        "status": "PROCESSING",
        "created_at": datetime.utcnow(),
        "processed_at": None
    })

    transactions_collection.insert_one(transaction_data)

    background_tasks.add_task(
        process_transaction,
        payload.transaction_id
    )

    return 

@app.get("/v1/transactions/{transaction_id}")
async def get_transaction(transaction_id: str):
    txn = transactions_collection.find_one(
        {"transaction_id": transaction_id},
        {"_id": 0}
    )

    if not txn:
        raise HTTPException(status_code=404, detail="Transaction not found")

    return txn
