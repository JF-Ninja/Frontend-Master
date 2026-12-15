
from fastapi import Depends, Header, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from redis.asyncio import Redis

from nbs_platform.config import Settings, get_settings
from nbs_platform.db import get_database
from nbs_platform.interfaces import (
    IAlertService,
    IAnalyticsService,
    IAssetService,
    IAuthService,
    IJwtService,
)
from nbs_platform.jwt_service import JwtService
from nbs_platform.redis_db import get_redis
from nbs_platform.redis_repository import RedisCacheRepository
from nbs_platform.repository.analytics_repository import AnalyticsRepository
from nbs_platform.repository.asset_repository import AssetRepository
from nbs_platform.repository.user_repository import UserRepository
from nbs_platform.service.alert_service import AlertService
from nbs_platform.service.analytics_service import AnalyticsService
from nbs_platform.service.asset_service import AssetService
from nbs_platform.service.auth_service import AuthService


def settings_dep() -> Settings:
    return get_settings()


def database_dep() -> AsyncIOMotorDatabase:
    return get_database()


def redis_dep() -> Redis:
    return get_redis()


def cache_dep(redis_client: Redis = Depends(redis_dep)) -> RedisCacheRepository:
    return RedisCacheRepository(redis_client)


def jwt_service_dep(
    settings: Settings = Depends(settings_dep),
    cache: RedisCacheRepository = Depends(cache_dep),
) -> IJwtService:
    return JwtService(settings.jwt, cache)


def auth_service_dep(
    database: AsyncIOMotorDatabase = Depends(database_dep),
    jwt_service: IJwtService = Depends(jwt_service_dep),
) -> IAuthService:
    return AuthService(UserRepository(database), jwt_service)


def asset_service_dep(database: AsyncIOMotorDatabase = Depends(database_dep)) -> IAssetService:
    return AssetService(AssetRepository(database))


def analytics_service_dep(
    database: AsyncIOMotorDatabase = Depends(database_dep),
    cache: RedisCacheRepository = Depends(cache_dep),
    settings: Settings = Depends(settings_dep),
) -> IAnalyticsService:
    return AnalyticsService(
        AnalyticsRepository(database),
        AssetRepository(database),
        cache,
        settings.redis.analytics_ttl_seconds,
    )


def alert_service_dep(database: AsyncIOMotorDatabase = Depends(database_dep)) -> IAlertService:
    return AlertService(AssetRepository(database))


async def current_user_dep(
    authorization: str | None = Header(default=None),
    jwt_service: IJwtService = Depends(jwt_service_dep),
    auth_service: IAuthService = Depends(auth_service_dep),
) -> dict:
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing bearer token")
    token = authorization.split(" ", 1)[1]
    payload = await jwt_service.decode(token)
    return await auth_service.me(payload["sub"])
