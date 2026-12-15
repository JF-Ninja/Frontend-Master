
from pydantic import BaseModel


class YearlyMetrics(BaseModel):
    year: int
    ndvi: float
    lst: float
    suhiMitigation: float
    sustainabilityScore: float


class AnalyticsResponse(BaseModel):
    assetId: str
    assetSlug: str
    scenario: str
    historical: list[YearlyMetrics]
    forecastArima: list[YearlyMetrics]
    forecastXgboost: list[YearlyMetrics]
    xaiDrivers: list[dict]
    units: dict[str, str]
    models: list[str]
