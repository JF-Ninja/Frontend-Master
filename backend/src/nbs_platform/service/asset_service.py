
from typing import Any

from fastapi import HTTPException, status

from nbs_platform.interfaces import IAssetRepository, IAssetService


class AssetService(IAssetService):
    def __init__(self, assets: IAssetRepository) -> None:
        self._assets = assets

    async def list_assets(self) -> list[dict[str, Any]]:
        return await self._assets.list_all()

    async def get_asset(self, asset_id: str) -> dict[str, Any]:
        asset = await self._assets.find_by_id(asset_id)
        if asset is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="NBS asset not found")
        return asset
