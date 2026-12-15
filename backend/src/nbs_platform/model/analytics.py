
from typing import Any


def analytics_document(
    asset_slug: str,
    historical: list[dict[str, Any]],
    forecasts: dict[str, Any],
) -> dict[str, Any]:
    return {
        "assetSlug": asset_slug,
        "historical": historical,
        "forecasts": forecasts,
        "units": {
            "ndvi": "index 0-1",
            "lst": "C",
            "suhiMitigation": "delta C",
            "sustainabilityScore": "percent",
        },
        "models": ["ARIMA", "XGBoost"],
        "scenarios": ["baseline", "heatwave"],
        "horizon": {"historical": "2018-2026", "forecast": "2027-2030"},
    }
