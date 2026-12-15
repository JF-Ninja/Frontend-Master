
from typing import Any


def alert_payload(
    asset_id: str,
    asset_name: str,
    score: float,
    threshold: float,
    scenario: str,
    risk_level: str,
    message: str,
) -> dict[str, Any]:
    return {
        "assetId": asset_id,
        "assetName": asset_name,
        "score": score,
        "threshold": threshold,
        "scenario": scenario,
        "riskLevel": risk_level,
        "message": message,
    }
