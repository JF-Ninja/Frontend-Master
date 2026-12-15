
from fastapi import APIRouter

from nbs_platform.api.alerts import router as alerts_router
from nbs_platform.api.analytics import router as analytics_router
from nbs_platform.api.assets import router as assets_router
from nbs_platform.api.auth import router as auth_router

api_router = APIRouter(prefix="/api")
api_router.include_router(auth_router)
api_router.include_router(auth_router, prefix="/v1")
api_router.include_router(assets_router)
api_router.include_router(analytics_router)
api_router.include_router(alerts_router)
