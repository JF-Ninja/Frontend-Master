
from fastapi import APIRouter, Depends, Query

from nbs_platform.dependencies import alert_service_dep, current_user_dep
from nbs_platform.interfaces import IAlertService
from nbs_platform.schema.alert import AlertEvaluateRequest, AlertEvaluateResponse, AlertItem

router = APIRouter(prefix="/alerts", tags=["alerts"])


@router.get("", response_model=AlertEvaluateResponse)
async def list_alerts(
    threshold: float = Query(default=60, ge=0, le=100),
    scenario: str = Query(default="baseline", pattern="^(baseline|heatwave)$"),
    _: dict = Depends(current_user_dep),
    service: IAlertService = Depends(alert_service_dep),
):
    return await _pack(service, threshold, scenario)


@router.post("/evaluate", response_model=AlertEvaluateResponse)
async def evaluate_alerts(
    payload: AlertEvaluateRequest,
    _: dict = Depends(current_user_dep),
    service: IAlertService = Depends(alert_service_dep),
):
    return await _pack(service, payload.threshold, payload.scenario)


async def _pack(service: IAlertService, threshold: float, scenario: str) -> dict:
    alerts = await service.evaluate(threshold, scenario)
    items = [AlertItem.model_validate(item) for item in alerts]
    counts = {
        "total": len(items),
        "critical": sum(1 for item in items if item.riskLevel == "critical"),
        "watch": sum(1 for item in items if item.riskLevel == "watch"),
    }
    return {
        "threshold": threshold,
        "scenario": scenario,
        "alerts": items,
        "counts": counts,
    }
