
from typing import Any

from nbs_platform.interfaces import IAlertService, IAssetRepository
from nbs_platform.model.alert import alert_payload


def score_for_scenario(asset: dict[str, Any], scenario: str) -> float:
    metrics = asset["currentMetrics"]
    if scenario == "heatwave":
        return float(metrics["sustainabilityScoreHeatwave"])
    return float(metrics["sustainabilityScore"])


def risk_level(score: float, threshold: float) -> str:
    if score >= threshold:
        return "stable"
    if score >= threshold - 12:
        return "watch"
    return "critical"


class AlertService(IAlertService):
    def __init__(self, assets: IAssetRepository) -> None:
        self._assets = assets

    async def evaluate(self, threshold: float, scenario: str) -> list[dict[str, Any]]:
        assets = await self._assets.list_all()
        alerts: list[dict[str, Any]] = []
        for asset in assets:
            score = score_for_scenario(asset, scenario)
            level = risk_level(score, threshold)
            if level == "stable":
                continue
            gap = round(threshold - score, 1)
            message = (
                f"{asset['name']} sustainability is {score:.1f}% under a {threshold:.0f}% threshold "
                f"({scenario} climate). Gap: {gap:.1f} points."
            )
            alerts.append(
                alert_payload(
                    asset_id=asset["id"],
                    asset_name=asset["name"],
                    score=score,
                    threshold=threshold,
                    scenario=scenario,
                    risk_level=level,
                    message=message,
                )
            )
        order = {"critical": 0, "watch": 1}
        alerts.sort(key=lambda item: (order.get(item["riskLevel"], 9), item["score"]))
        return alerts
