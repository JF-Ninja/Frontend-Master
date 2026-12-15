
from fastapi import APIRouter, Depends

from nbs_platform.dependencies import asset_service_dep, current_user_dep
from nbs_platform.interfaces import IAssetService
from nbs_platform.schema.asset import AssetResponse

router = APIRouter(prefix="/assets", tags=["assets"])


@router.get("", response_model=list[AssetResponse])
async def list_assets(
    _: dict = Depends(current_user_dep),
    service: IAssetService = Depends(asset_service_dep),
):
    return await service.list_assets()


@router.get("/{asset_id}", response_model=AssetResponse)
async def get_asset(
    asset_id: str,
    _: dict = Depends(current_user_dep),
    service: IAssetService = Depends(asset_service_dep),
):
    return await service.get_asset(asset_id)
