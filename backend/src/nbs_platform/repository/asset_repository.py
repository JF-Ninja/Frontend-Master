
from typing import Any

from motor.motor_asyncio import AsyncIOMotorDatabase

from nbs_platform.db_repository import MongoRepository
from nbs_platform.interfaces import IAssetRepository


class AssetRepository(MongoRepository, IAssetRepository):
    def __init__(self, database: AsyncIOMotorDatabase) -> None:
        super().__init__(database, "assets")

    async def list_all(self) -> list[dict[str, Any]]:
        return await self.find_many({})

    async def find_by_slug(self, slug: str) -> dict[str, Any] | None:
        return await self.find_one({"slug": slug})

    async def upsert_by_slug(self, slug: str, document: dict[str, Any]) -> None:
        await self._collection.replace_one({"slug": slug}, document, upsert=True)

    async def delete_unseeded(self, slugs: list[str]) -> None:
        await self._collection.delete_many({"slug": {"$nin": slugs}})
