
from typing import Any

from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorCollection, AsyncIOMotorDatabase


def serialize(document: dict[str, Any] | None) -> dict[str, Any] | None:
    if document is None:
        return None
    payload = dict(document)
    if "_id" in payload:
        payload["id"] = str(payload.pop("_id"))
    return payload


class MongoRepository:
    def __init__(self, database: AsyncIOMotorDatabase, collection_name: str) -> None:
        self._collection: AsyncIOMotorCollection = database[collection_name]

    async def insert_one(self, document: dict[str, Any]) -> str:
        result = await self._collection.insert_one(document)
        return str(result.inserted_id)

    async def insert_many(self, documents: list[dict[str, Any]]) -> int:
        if not documents:
            return 0
        result = await self._collection.insert_many(documents)
        return len(result.inserted_ids)

    async def find_by_id(self, document_id: str) -> dict[str, Any] | None:
        if not ObjectId.is_valid(document_id):
            return None
        document = await self._collection.find_one({"_id": ObjectId(document_id)})
        return serialize(document)

    async def find_one(self, query: dict[str, Any]) -> dict[str, Any] | None:
        document = await self._collection.find_one(query)
        return serialize(document)

    async def find_many(self, query: dict[str, Any] | None = None) -> list[dict[str, Any]]:
        cursor = self._collection.find(query or {})
        return [serialize(item) for item in await cursor.to_list(length=500)]

    async def count(self, query: dict[str, Any] | None = None) -> int:
        return await self._collection.count_documents(query or {})
