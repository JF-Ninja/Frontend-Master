
from typing import Any

from motor.motor_asyncio import AsyncIOMotorDatabase

from nbs_platform.db_repository import MongoRepository
from nbs_platform.interfaces import IAnalyticsRepository


class AnalyticsRepository(MongoRepository, IAnalyticsRepository):
    def __init__(self, database: AsyncIOMotorDatabase) -> None:
        super().__init__(database, "analytics")

    async def find_by_asset_id(self, asset_id: str) -> dict[str, Any] | None:
        return await self.find_one({"assetId": asset_id})

    async def delete_unseeded(self, asset_ids: list[str]) -> None:
        await self._collection.delete_many({"assetId": {"$nin": asset_ids}})

    async def delete_for_assets(self, asset_ids: list[str]) -> None:
        await self._collection.delete_many({"assetId": {"$in": asset_ids}})
