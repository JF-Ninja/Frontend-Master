
from nbs_platform.logger import logger
from nbs_platform.model.analytics import analytics_document
from nbs_platform.model.asset import asset_document
from nbs_platform.model.user import user_document
from nbs_platform.repository.analytics_repository import AnalyticsRepository
from nbs_platform.repository.asset_repository import AssetRepository
from nbs_platform.repository.user_repository import UserRepository
from nbs_platform.utils import hash_password
from nbs_platform.interfaces import ICacheRepository

NDVI_LST_COOLING = 4.0


def _polygon(lat: float, lng: float, dlat: float, dlng: float) -> dict:
    ring = [
        [lng - dlng, lat - dlat],
        [lng + dlng, lat - dlat],
        [lng + dlng, lat + dlat],
        [lng - dlng, lat + dlat],
        [lng - dlng, lat - dlat],
    ]
    return {"type": "Polygon", "coordinates": [ring]}


def _build_historical(ndvi_current: float, lst_current: float, suhi_current: float, score_current: float) -> list[dict]:
    """Build a calibrated 2018-2026 series ending at the current park metrics.

    The 2026 anchors use Astana's park/recreation reference values (NDVI 0.48,
    LST 28.6 C) and then adjust for canopy, irrigation, impervious cover, and
    park geometry. The backward offsets represent a modest warming and
    maturation trend while keeping every final chart value consistent with the
    asset card and risk evaluator.
    """
    years = list(range(2018, 2027))
    ndvi_offsets = [0.12, 0.11, 0.095, 0.08, 0.065, 0.05, 0.035, 0.018, 0.0]
    climate_lst_offsets = [2.4, 2.1, 1.8, 1.45, 1.1, 0.8, 0.55, 0.25, 0.0]
    suhi_offsets = [0.8, 0.72, 0.62, 0.5, 0.38, 0.26, 0.16, 0.08, 0.0]
    score_offsets = [12.0, 10.5, 9.0, 7.5, 5.8, 4.2, 2.6, 1.2, 0.0]
    rows = []
    for index, year in enumerate(years):
        rows.append(
            {
                "year": year,
                "ndvi": round(max(0.05, min(0.95, ndvi_current - ndvi_offsets[index])), 3),
                "lst": round(
                    lst_current
                    - climate_lst_offsets[index]
                    - NDVI_LST_COOLING * ((ndvi_current - ndvi_offsets[index]) - ndvi_current),
                    2,
                ),
                "suhiMitigation": round(max(0.1, suhi_current - suhi_offsets[index]), 2),
                "sustainabilityScore": round(max(5.0, min(99.0, score_current - score_offsets[index])), 1),
            }
        )
    return rows


def _forecast_from_last(
    last: dict,
    scenario: str,
    model: str,
    heatwave_score: float | None = None,
) -> list[dict]:
    """Project 2027-2030 from the calibrated 2026 endpoint.

    Heatwave forecasts use the asset's heatwave score anchor, while the
    biophysical series starts from the observed 2026 park state and applies a
    hotter, drier trajectory. ARIMA is intentionally more conservative than
    XGBoost for the baseline and more damaging under the extreme scenario.
    """
    years = [2027, 2028, 2029, 2030]
    heat = scenario == "heatwave"
    if model == "ARIMA":
        ndvi_step = -0.020 if heat else -0.006
        lst_step = 1.35 if heat else 0.25
        suhi_step = -0.24 if heat else -0.05
        score_step = -4.2 if heat else -1.8
    else:
        ndvi_step = -0.014 if heat else -0.002
        lst_step = 1.05 if heat else 0.14
        suhi_step = -0.16 if heat else -0.02
        score_step = -3.2 if heat else -0.8

    rows = []
    ndvi = last["ndvi"]
    lst = last["lst"]
    suhi = last["suhiMitigation"]
    score = heatwave_score if heat and heatwave_score is not None else last["sustainabilityScore"]
    for year in years:
        previous_ndvi = ndvi
        ndvi = max(0.05, min(0.95, ndvi + ndvi_step))
        ndvi_change = ndvi - previous_ndvi
        lst = round(lst + lst_step - NDVI_LST_COOLING * ndvi_change, 2)
        suhi = round(max(0.05, suhi + suhi_step), 2)
        score = round(max(5.0, min(99.0, score + score_step)), 1)
        rows.append(
            {
                "year": year,
                "ndvi": round(ndvi, 3),
                "lst": lst,
                "suhiMitigation": suhi,
                "sustainabilityScore": score,
            }
        )
    return rows


ASSETS_SEED = [
    {
        "slug": "botanical-garden",
        "name": "Astana Botanical Garden",
        "center": (51.106, 71.416),
                "geometry": {
            "type": "Polygon",
            "coordinates": [
                [
                    [71.4109596, 51.1113908],
                    [71.4250036, 51.109376],
                    [71.42178518457644, 51.10102309293495],
                    [71.4077593, 51.1027776],
                    [71.4109596, 51.1113908],
                ]
            ],
        },
        "area_ha": 97.34,
        "established": 2018,
        "nbs_type": "Botanical garden / urban forest",
        "description": "Large irrigated botanical garden providing canopy cooling and habitat connectivity in southern Astana.",
        "metrics": {
            "ndvi": 0.68,
            "lst": 27.1,
            "suhiMitigation": 3.5,
            "sustainabilityScore": 84.0,
            "sustainabilityScoreHeatwave": 66.0,
        },
        "xai": [
            {"driver": "Heatwaves & Precipitation Deficit", "contribution": 42},
            {"driver": "Surrounding Built-up Density", "contribution": 30},
            {"driver": "Anthropogenic Footfall", "contribution": 28},
        ],
        "hist": (0.68, 27.1, 3.5, 84.0),
    },
        {
            "slug": "central-park",
            "name": "Central Park",
            "center": (51.157126, 71.41898),
             "geometry": {
            "type": "Polygon",
            "coordinates": [
                [
                    [71.4118008, 51.157157],
                    [71.4193902, 51.1597454],
                    [71.420748, 51.1596175],
                    [71.4233331, 51.1575819],
                    [71.4238497, 51.1570119],
                    [71.4242812, 51.1565028],
                    [71.4253878, 51.1545939],
                    [71.4267484, 51.1519986],
                    [71.4215589, 51.1510638],
                    [71.4197319, 51.1535168],
                    [71.413943, 51.1524666],
                    [71.4128807, 51.1544678],
                    [71.4118008, 51.157157],
                ]
            ],
        },
            "area_ha": 60.17,
            "established": 2008,
            "nbs_type": "City park / recreation canopy",
            "description": "High-visitation central park with mature trees and strong recreational pressure on turf and soil.",
            "metrics": {
                "ndvi": 0.58,
                "lst": 28.4,
                "suhiMitigation": 2.5,
                "sustainabilityScore": 74.0,
                "sustainabilityScoreHeatwave": 56.0,
            },
        "xai": [
            {"driver": "Anthropogenic Footfall", "contribution": 35},
            {"driver": "Heatwaves & Precipitation Deficit", "contribution": 35},
            {"driver": "Surrounding Built-up Density", "contribution": 30},
        ],
        "hist": (0.58, 28.4, 2.5, 74.0),
    },
    {
        "slug": "presidential-park",
        "name": "Presidential Park",
        "center": (51.124068, 71.458393),
                "geometry": {
            "type": "Polygon",
            "coordinates": [
                [
                    [71.4487037, 51.1307534],
                    [71.457636, 51.1293234],
                    [71.4577515, 51.128408],
                    [71.4579591, 51.1278165],
                    [71.458331, 51.127414],
                    [71.459447, 51.1270082],
                    [71.4685547, 51.1244885],
                    [71.4668236, 51.1203518],
                    [71.4569102, 51.120989],
                    [71.4559033, 51.1209827],
                    [71.4549814, 51.1206501],
                    [71.4544562, 51.120226],
                    [71.4539835, 51.1196078],
                    [71.4471136, 51.1206676],
                    [71.4532882, 51.1233123],
                    [71.4543879, 51.126222],
                    [71.4524452, 51.1285637],
                    [71.4487037, 51.1307534],
                ]
            ],
        },
        "area_ha": 84.71,
        "established": 2006,
        "nbs_type": "Ceremonial park / irrigated lawns",
        "description": "Formal park adjacent to government precincts; irrigation-dependent lawns with mixed tree belts.",
        "metrics": {
            "ndvi": 0.61,
            "lst": 28.0,
            "suhiMitigation": 2.9,
            "sustainabilityScore": 77.0,
            "sustainabilityScoreHeatwave": 59.0,
        },
        "xai": [
            {"driver": "Heatwaves & Precipitation Deficit", "contribution": 40},
            {"driver": "Surrounding Built-up Density", "contribution": 34},
            {"driver": "Anthropogenic Footfall", "contribution": 26},
        ],
        "hist": (0.61, 28.0, 2.9, 77.0),
    },
    {
        "slug": "triathlon-park",
        "name": "Triathlon Park",
        "center": (51.135668, 71.450266),
                "geometry": {
            "type": "Polygon",
            "coordinates": [
                [
                    [71.4444972, 51.1386196],
                    [71.445301, 51.138487],
                    [71.4458244, 51.1391285],
                    [71.4476059, 51.1389046],
                    [71.4478495, 51.1392056],
                    [71.451655, 51.1386135],
                    [71.4525577, 51.1387165],
                    [71.4558482, 51.1340491],
                    [71.4544027, 51.1338957],
                    [71.4541445, 51.133233],
                    [71.4533188, 51.1323126],
                    [71.4516267, 51.1317013],
                    [71.4487172, 51.1321717],
                    [71.4444972, 51.1386196],
                ]
            ],
        },
        "area_ha": 40.23,
        "established": 2012,
        "nbs_type": "Sports park / water-edge greening",
        "description": "Linear sports landscape around the triathlon course with fragmented canopy and sealed paths.",
        "metrics": {
            "ndvi": 0.49,
            "lst": 29.8,
            "suhiMitigation": 1.8,
            "sustainabilityScore": 63.0,
            "sustainabilityScoreHeatwave": 43.0,
        },
        "xai": [
            {"driver": "Surrounding Built-up Density", "contribution": 37},
            {"driver": "Heatwaves & Precipitation Deficit", "contribution": 38},
            {"driver": "Anthropogenic Footfall", "contribution": 25},
        ],
        "hist": (0.49, 29.8, 1.8, 63.0),
    },
    {
        "slug": "linear-park",
        "name": "Linear Park",
        "center": (51.118566, 71.426646),
                "geometry": {
            "type": "Polygon",
            "coordinates": [
                [
                    [71.42587645509184, 51.120731871918025],
                    [71.4288978, 51.1202699],
                    [71.42736390302792, 51.11636820011768],
                    [71.4244224, 51.1168676],
                    [71.42587645509184, 51.120731871918025],
                ]
            ],
        },
        "area_ha": 9.56,
        "established": 2017,
        "nbs_type": "Green corridor / riverine belt",
        "description": "Narrow ecological corridor linking neighborhoods; high edge-to-area ratio increases heat exposure.",
        "metrics": {
            "ndvi": 0.45,
            "lst": 30.2,
            "suhiMitigation": 1.6,
            "sustainabilityScore": 59.0,
            "sustainabilityScoreHeatwave": 39.0,
        },
        "xai": [
            {"driver": "Surrounding Built-up Density", "contribution": 45},
            {"driver": "Heatwaves & Precipitation Deficit", "contribution": 36},
            {"driver": "Anthropogenic Footfall", "contribution": 19},
        ],
        "hist": (0.45, 30.2, 1.6, 59.0),
    },
    {
        "slug": "zhetisu-park",
        "name": "Zhetisu Park",
        "center": (51.135812, 71.438563),
                "geometry": {
            "type": "Polygon",
            "coordinates": [
                [
                    [71.4363715, 51.1383472],
                    [71.4369814, 51.1384119],
                    [71.436868, 51.1387267],
                    [71.4387907, 51.1390766],
                    [71.4391119, 51.1379464],
                    [71.4413017, 51.1382874],
                    [71.4419733, 51.1370622],
                    [71.4412467, 51.136147],
                    [71.4410927, 51.1353035],
                    [71.4410259, 51.1349379],
                    [71.4412288, 51.1345845],
                    [71.4407054, 51.1337652],
                    [71.4402341, 51.1335206],
                    [71.438939, 51.1329952],
                    [71.4349139, 51.1336675],
                    [71.4355935, 51.1353474],
                    [71.4361713, 51.1355167],
                    [71.4359515, 51.1363968],
                    [71.4372134, 51.1368942],
                    [71.4363715, 51.1383472],
                ]
            ],
        },

        "area_ha": 21.14,
        "established": 2015,
        "nbs_type": "Neighborhood park / community greening",
        "description": "District-scale park serving residential catchments with mixed young plantations and play lawns.",
        "metrics": {
            "ndvi": 0.54,
            "lst": 29.0,
            "suhiMitigation": 2.2,
            "sustainabilityScore": 69.0,
            "sustainabilityScoreHeatwave": 50.0,
        },
        "xai": [
            {"driver": "Anthropogenic Footfall", "contribution": 25},
            {"driver": "Heatwaves & Precipitation Deficit", "contribution": 40},
            {"driver": "Surrounding Built-up Density", "contribution": 35},
        ],
        "hist": (0.54, 29.0, 2.2, 69.0),
    },
]


async def seed_database(
    user_repository: UserRepository,
    asset_repository: AssetRepository,
    analytics_repository: AnalyticsRepository,
    cache: ICacheRepository | None = None,
) -> None:
    if await user_repository.find_by_email("researcher@aitu.edu.kz") is None:
        await user_repository.insert(
            user_document(
                email="researcher@aitu.edu.kz",
                password_hash=hash_password("astana2026"),
                name="AITU Urban Researcher",
                city="Astana",
                role="analyst",
            )
        )
        logger.info("Seeded demo user researcher@aitu.edu.kz")

    for item in ASSETS_SEED:
        doc = asset_document(
            slug=item["slug"],
            name=item["name"],
            center=item["center"],
            geometry=item["geometry"],
            area_ha=item["area_ha"],
            established=item["established"],
            nbs_type=item["nbs_type"],
            description=item["description"],
            current_metrics=item["metrics"],
            xai_drivers=item["xai"],
        )
        await asset_repository.upsert_by_slug(item["slug"], doc)

    await asset_repository.delete_unseeded([item["slug"] for item in ASSETS_SEED])
    assets = await asset_repository.list_all()
    slug_to_id = {asset["slug"]: asset["id"] for asset in assets}
    analytics_docs = []
    for item in ASSETS_SEED:
        historical = _build_historical(*item["hist"])
        last = historical[-1]
        heatwave_score = item["metrics"]["sustainabilityScoreHeatwave"]
        forecasts = {
            "baseline": {
                "ARIMA": _forecast_from_last(last, "baseline", "ARIMA"),
                "XGBoost": _forecast_from_last(last, "baseline", "XGBoost"),
            },
            "heatwave": {
                "ARIMA": _forecast_from_last(last, "heatwave", "ARIMA", heatwave_score),
                "XGBoost": _forecast_from_last(last, "heatwave", "XGBoost", heatwave_score),
            },
        }
        document = analytics_document(item["slug"], historical, forecasts)
        document["assetId"] = slug_to_id[item["slug"]]
        analytics_docs.append(document)

    asset_ids = [document["assetId"] for document in analytics_docs]
    await analytics_repository.delete_unseeded(asset_ids)
    await analytics_repository.delete_for_assets(asset_ids)
    await analytics_repository.insert_many(analytics_docs)
    if cache is not None:
        for asset_id in asset_ids:
            await cache.delete(f"analytics:{asset_id}:baseline")
            await cache.delete(f"analytics:{asset_id}:heatwave")
    logger.info("Refreshed assets and analytics for {} assets", len(analytics_docs))
