import { useEffect } from "react";
import { useDispatch, useSelector } from "react-redux";
import { setDrawerOpen, setMapBase, toggleSidebar } from "../../../app/uiSlice.js";
import { useRiskEvaluator } from "../../../shared/hooks/useRiskEvaluator.js";
import { fetchAssets, selectAsset } from "../catalogSlice.js";
import AstanaMapPresenter from "../components/AstanaMapPresenter.jsx";
import SidebarAssetListPresenter from "../components/SidebarAssetListPresenter.jsx";

export default function NbsMapCatalogContainer({ profileSlot, alertsSlot }) {
  const dispatch = useDispatch();
  const { assets, selectedAssetId, status, error } = useSelector((state) => state.catalog);
  const { sidebarCollapsed, mapBase } = useSelector((state) => state.ui);
  const scenario = useSelector((state) => state.analytics.scenario);
  const threshold = useSelector((state) => state.alerts.threshold);
  const evaluated = useRiskEvaluator(assets, scenario, threshold);
  useEffect(() => {
    if (status === "idle") {dispatch(fetchAssets());}}, [dispatch, status]);

  const handleSelect = (assetId) => {dispatch(selectAsset(assetId));dispatch(setDrawerOpen(true));};

  return (
    <>
      <AstanaMapPresenter
        assets={evaluated}
        selectedAssetId={selectedAssetId}
        mapBase={mapBase}
        onSelect={handleSelect}
        onMapBaseChange={(value) => dispatch(setMapBase(value))}
        sidebarCollapsed={sidebarCollapsed}
      />
      <SidebarAssetListPresenter
        collapsed={sidebarCollapsed}
        onToggle={() => dispatch(toggleSidebar())}
        assets={evaluated}
        selectedAssetId={selectedAssetId}
        onSelect={handleSelect}
        status={status}
        error={error}
        onRetry={() => dispatch(fetchAssets())}
        footer={
          <div className="space-y-3">
            {alertsSlot}
            {profileSlot}
          </div>
        }
      />
    </>
  );
}
