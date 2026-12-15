import { useEffect } from "react";
import { MapContainer, Polygon, Popup, TileLayer, useMap } from "react-leaflet";
import { Layers, Map as MapIcon } from "lucide-react";
import { RISK_COLORS } from "../../../shared/hooks/useRiskEvaluator.js";

const ASTANA_CENTER = [51.128, 71.43];

const TILES = {
  map: {
    url: "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
    attribution: "&copy; OpenStreetMap contributors",
  },
  satellite: {
    url: "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
    attribution: "Tiles &copy; Esri",
  },
};

function geoJsonRingToLatLngs(geometry) {
  if (!geometry?.coordinates?.[0]) {
    return [];
  }
  return geometry.coordinates[0].map(([lng, lat]) => [lat, lng]);
}

function MapFlyTo({ selected }) {
  const map = useMap();
  const selectedId = selected?.id;
  const lat = selected?.center?.lat;
  const lng = selected?.center?.lng;
  useEffect(() => {
    if (!selectedId || lat == null || lng == null) {
      return;
    }
    map.flyTo([lat, lng], 15, { duration: 0.85 });
  }, [map, selectedId, lat, lng]);
  return null;
}

function MapInvalidate({ sidebarCollapsed }) {
  const map = useMap();
  useEffect(() => {
    const timer = window.setTimeout(() => map.invalidateSize(), 220);
    return () => window.clearTimeout(timer);
  }, [map, sidebarCollapsed]);
  return null;
}

export default function AstanaMapPresenter({
  assets,
  selectedAssetId,
  mapBase,
  onSelect,
  onMapBaseChange,
  sidebarCollapsed,
}) {
  const selected = assets.find((asset) => asset.id === selectedAssetId);
  const tiles = TILES[mapBase] || TILES.map;

  return (
    <div className="absolute inset-0">
      <MapContainer
        center={ASTANA_CENTER}
        zoom={12}
        minZoom={11}
        maxZoom={18}
        zoomControl={false}
        className="h-full w-full"
      >
        <TileLayer key={mapBase} url={tiles.url} attribution={tiles.attribution} />
        <MapFlyTo selected={selected} />
        <MapInvalidate sidebarCollapsed={sidebarCollapsed} />
        {assets.map((asset) => {
          const positions = geoJsonRingToLatLngs(asset.geometry);
          const color = RISK_COLORS[asset.riskLevel] || RISK_COLORS.watch;
          const isSelected = asset.id === selectedAssetId;
          return (
            <Polygon
              key={asset.id}
              positions={positions}
              pathOptions={{
                color,
                weight: isSelected ? 3 : 1.5,
                fillColor: color,
                fillOpacity: isSelected ? 0.45 : 0.28,
              }}
              eventHandlers={{ click: () => onSelect(asset.id) }}
            >
              <Popup>
                <div className="min-w-[180px]">
                  <p className="font-semibold">{asset.name}</p>
                  <p className="text-xs text-slate-500">{asset.nbsType}</p>
                  <p className="mt-1 text-xs">Sustainability {asset.riskScore?.toFixed(1)}%</p>
                </div>
              </Popup>
            </Polygon>
          );
        })}
      </MapContainer>

      <div className="absolute bottom-5 left-1/2 z-[500] flex -translate-x-1/2 overflow-hidden rounded-none bg-white shadow-panel">
        <button
          type="button"
          onClick={() => onMapBaseChange("map")}
          className={`flex items-center gap-1.5 px-4 py-2 text-xs font-semibold ${mapBase === "map" ? "bg-teal-700 text-white" : "text-slate-600"}`}
        >
          <MapIcon className="h-3.5 w-3.5" />
          Map
        </button>
        <button
          type="button"
          onClick={() => onMapBaseChange("satellite")}
          className={`flex items-center gap-1.5 px-4 py-2 text-xs font-semibold ${mapBase === "satellite" ? "bg-teal-700 text-white" : "text-slate-600"}`}
        >
          <Layers className="h-3.5 w-3.5" />
          Satellite
        </button>
      </div>
    </div>
  );
}
