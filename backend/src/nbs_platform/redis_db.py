
from redis.asyncio import Redis

from nbs_platform.config import get_settings
from nbs_platform.logger import logger

_redis: Redis | None = None


async def connect_redis() -> Redis:
    global _redis
    if _redis is None:
        settings = get_settings()
        _redis = Redis.from_url(settings.redis.url, decode_responses=True)
        await _redis.ping()
        logger.info("Connected to Redis")
    return _redis


async def disconnect_redis() -> None:
    global _redis
    if _redis is not None:
        await _redis.close()
        _redis = None
        logger.info("Redis connection closed")


def get_redis() -> Redis:
    if _redis is None:
        raise RuntimeError("Redis is not initialized")
    return _redis
