
from pydantic import BaseModel, Field


class GeoPoint(BaseModel):
    lat: float
    lng: float


class StatusMessage(BaseModel):
    detail: str
