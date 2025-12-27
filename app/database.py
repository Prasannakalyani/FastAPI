from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
db = client["transactions_db"]
transactions_collection = db["transactions"]

transactions_collection.create_index("transaction_id", unique=True)
