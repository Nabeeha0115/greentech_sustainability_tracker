import os
from datetime import datetime
from pymongo import MongoClient
from bson import ObjectId
from ..models.transform import transform_doc

MONGO_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("MONGODB_DB", "greentech")
COLL = os.getenv("MONGODB_COLLECTION", "metrics")

class MongoService:
    def __init__(self):
        self.client = MongoClient(MONGO_URI)
        self.db = self.client[DB_NAME]
        self.col = self.db[COLL]

    def insert_metric(self, doc: dict):
        res = self.col.insert_one(doc)
        return res.inserted_id

    def get_metrics(self, limit: int = 100):
        docs = list(self.col.find().sort("timestamp", -1).limit(limit))
        return [transform_doc(d) for d in docs]
