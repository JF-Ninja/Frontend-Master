
from typing import Any


def asset_document(
    slug: str,
    name: str,
    center: tuple[float, float],
    geometry: dict[str, Any],
    area_ha: float,
    established: int,
    nbs_type: str,
    description: str,
    current_metrics: dict[str, Any],
    xai_drivers: list[dict[str, Any]],
) -> dict[str, Any]:
    lat, lng = center
    return {
        "slug": slug,
        "name": name,
        "city": "Astana",
        "country": "Kazakhstan",
        "center": {"lat": lat, "lng": lng},
        "geometry": geometry,
        "areaHa": area_ha,
        "established": established,
        "nbsType": nbs_type,
        "description": description,
        "currentMetrics": current_metrics,
        "xaiDrivers": xai_drivers,
    }
