
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from nbs_platform.config import get_settings
from nbs_platform.db import connect_mongo, disconnect_mongo, get_database
from nbs_platform.logger import configure_logger, logger
from nbs_platform.middleware import RequestContextMiddleware
from nbs_platform.redis_db import connect_redis, disconnect_redis
from nbs_platform.redis_db import get_redis
from nbs_platform.redis_repository import RedisCacheRepository
from nbs_platform.repository.analytics_repository import AnalyticsRepository
from nbs_platform.repository.asset_repository import AssetRepository
from nbs_platform.repository.user_repository import UserRepository
from nbs_platform.router import api_router
from nbs_platform.seeder import seed_database


@asynccontextmanager
async def lifespan(_app: FastAPI):
    configure_logger()
    await connect_mongo()
    await connect_redis()
    database = get_database()
    await seed_database(
        UserRepository(database),
        AssetRepository(database),
        AnalyticsRepository(database),
        RedisCacheRepository(get_redis()),
    )
    logger.info("NBS-Pulse backend ready")
    yield
    await disconnect_redis()
    await disconnect_mongo()


def create_app() -> FastAPI:
    settings = get_settings()
    application = FastAPI(
        title=settings.app.name,
        version="1.0.0",
        description="Geospatial analytics API for urban Nature-Based Solutions in Astana.",
        lifespan=lifespan,
    )
    origins = [item.strip() for item in settings.app.cors_origins.split(",") if item.strip()]
    application.add_middleware(RequestContextMiddleware)
    wildcard = origins == ["*"]
    application.add_middleware(
        CORSMiddleware,
        allow_origins=["*"] if wildcard else origins,
        allow_credentials=not wildcard,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    application.include_router(api_router)

    @application.get("/api/health")
    async def health():
        return {"status": "ok", "service": settings.app.name}

    return application


app = create_app()
