
from typing import Any

from motor.motor_asyncio import AsyncIOMotorDatabase

from nbs_platform.db_repository import MongoRepository
from nbs_platform.interfaces import IUserRepository


class UserRepository(MongoRepository, IUserRepository):
    def __init__(self, database: AsyncIOMotorDatabase) -> None:
        super().__init__(database, "users")

    async def find_by_email(self, email: str) -> dict[str, Any] | None:
        return await self.find_one({"email": email.lower()})

    async def insert(self, document: dict[str, Any]) -> str:
        return await self.insert_one(document)
