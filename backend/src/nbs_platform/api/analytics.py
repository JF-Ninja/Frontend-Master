
from fastapi import APIRouter, Depends, Query

from nbs_platform.dependencies import analytics_service_dep, current_user_dep
from nbs_platform.interfaces import IAnalyticsService
from nbs_platform.schema.analytics import AnalyticsResponse

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/{asset_id}", response_model=AnalyticsResponse)
async def get_analytics(
    asset_id: str,
    scenario: str = Query(default="baseline", pattern="^(baseline|heatwave)$"),
    _: dict = Depends(current_user_dep),
    service: IAnalyticsService = Depends(analytics_service_dep),
):
    return await service.get_asset_analytics(asset_id, scenario)
