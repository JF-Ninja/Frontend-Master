
from pydantic import BaseModel, Field


class AlertEvaluateRequest(BaseModel):
    threshold: float = Field(ge=0, le=100)
    scenario: str = Field(pattern="^(baseline|heatwave)$")


class AlertItem(BaseModel):
    assetId: str
    assetName: str
    score: float
    threshold: float
    scenario: str
    riskLevel: str
    message: str


class AlertEvaluateResponse(BaseModel):
    threshold: float
    scenario: str
    alerts: list[AlertItem]
    counts: dict[str, int]
