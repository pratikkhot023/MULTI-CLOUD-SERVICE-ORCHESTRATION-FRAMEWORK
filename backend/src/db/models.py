"""Persistence utilities backed by MongoDB."""
from __future__ import annotations

import os
from typing import Dict, List

from pymongo import MongoClient

from backend.src.utils.logger import logger


class ServiceRepository:
    def __init__(self) -> None:
        uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
        self.client = MongoClient(uri)
        self.collection = self.client["orchestrator"]["services"]

    def insert(self, document: Dict) -> str:
        result = self.collection.insert_one(document)
        logger.debug("Inserted service %s", result.inserted_id)
        return str(result.inserted_id)

    def list_all(self) -> List[Dict]:
        return list(self.collection.find({}, {"_id": 0}))

    def delete(self, resource_id: str) -> int:
        result = self.collection.delete_one({"resource_id": resource_id})
        return result.deleted_count
