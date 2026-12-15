
from typing import Any

from pydantic import BaseModel

from nbs_platform.schema.common import GeoPoint


class CurrentMetrics(BaseModel):
    ndvi: float
    lst: float
    suhiMitigation: float
    sustainabilityScore: float
    sustainabilityScoreHeatwave: float


class XaiDriver(BaseModel):
    driver: str
    contribution: float


class AssetResponse(BaseModel):
    id: str
    slug: str
    name: str
    city: str
    country: str
    center: GeoPoint
    geometry: dict[str, Any]
    areaHa: float
    established: int
    nbsType: str
    description: str
    currentMetrics: CurrentMetrics
    xaiDrivers: list[XaiDriver]
