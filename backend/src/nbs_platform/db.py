
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

from nbs_platform.config import get_settings
from nbs_platform.logger import logger

_client: AsyncIOMotorClient | None = None
_database: AsyncIOMotorDatabase | None = None


async def connect_mongo() -> AsyncIOMotorDatabase:
    global _client, _database
    settings = get_settings()
    if _client is None:
        _client = AsyncIOMotorClient(settings.mongo.uri)
        _database = _client[settings.mongo.db]
        await _ensure_indexes(_database)
        logger.info("Connected to MongoDB database {}", settings.mongo.db)
    return _database


async def disconnect_mongo() -> None:
    global _client, _database
    if _client is not None:
        _client.close()
        _client = None
        _database = None
        logger.info("MongoDB connection closed")


def get_database() -> AsyncIOMotorDatabase:
    if _database is None:
        raise RuntimeError("MongoDB is not initialized")
    return _database


async def _ensure_indexes(database: AsyncIOMotorDatabase) -> None:
    await database.users.create_index("email", unique=True)
    await database.assets.create_index("slug", unique=True)
    await database.analytics.create_index("assetId", unique=True)
