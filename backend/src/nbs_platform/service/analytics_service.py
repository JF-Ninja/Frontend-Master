
from typing import Any

from fastapi import HTTPException, status

from nbs_platform.interfaces import (
    IAnalyticsRepository,
    IAnalyticsService,
    IAssetRepository,
    ICacheRepository,
)


class AnalyticsService(IAnalyticsService):
    def __init__(
        self,
        analytics: IAnalyticsRepository,
        assets: IAssetRepository,
        cache: ICacheRepository,
        ttl_seconds: int,
    ) -> None:
        self._analytics = analytics
        self._assets = assets
        self._cache = cache
        self._ttl = ttl_seconds

    async def get_asset_analytics(self, asset_id: str, scenario: str) -> dict[str, Any]:
        if scenario not in {"baseline", "heatwave"}:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Unknown climate scenario")

        cache_key = f"analytics:{asset_id}:{scenario}"
        cached = await self._cache.get_json(cache_key)
        if cached is not None:
            return cached

        asset = await self._assets.find_by_id(asset_id)
        if asset is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="NBS asset not found")

        document = await self._analytics.find_by_asset_id(asset_id)
        if document is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Analytics not found for asset")

        payload = {
            "assetId": asset_id,
            "assetSlug": document["assetSlug"],
            "scenario": scenario,
            "historical": document["historical"],
            "forecastArima": document["forecasts"][scenario]["ARIMA"],
            "forecastXgboost": document["forecasts"][scenario]["XGBoost"],
            "xaiDrivers": asset["xaiDrivers"],
            "units": document["units"],
            "models": document["models"],
        }
        await self._cache.set_json(cache_key, payload, self._ttl)
        return payload
