import { useEffect } from "react";
import { useDispatch, useSelector } from "react-redux";
import { X } from "lucide-react";
import { setDrawerOpen } from "../../../app/uiSlice.js";
import ErrorBanner from "../../../shared/components/ErrorBanner.jsx";
import PanelCard from "../../../shared/components/PanelCard.jsx";
import Spinner from "../../../shared/components/Spinner.jsx";
import { fetchAnalytics, setScenario } from "../analyticsSlice.js";
import ForecastComparisonPresenter from "../components/ForecastComparisonPresenter.jsx";
import NdviLstChartPresenter from "../components/NdviLstChartPresenter.jsx";
import XaiDriversPresenter from "../components/XaiDriversPresenter.jsx";

export default function AnalyticsDrawerContainer() {
  const dispatch = useDispatch();
  const open = useSelector((state) => state.ui.drawerOpen);
  const selectedAssetId = useSelector((state) => state.catalog.selectedAssetId);
  const assets = useSelector((state) => state.catalog.assets);
  const { scenario, data, status, error } = useSelector((state) => state.analytics);
  const asset = assets.find((item) => item.id === selectedAssetId);

  useEffect(() => {
    if (selectedAssetId) {
      dispatch(fetchAnalytics({ assetId: selectedAssetId, scenario }));
    }
  }, [dispatch, selectedAssetId, scenario]);

  return (
    <aside
      className={`absolute bottom-0 right-0 top-0 z-[600] w-[420px] transform bg-white shadow-panel transition-transform duration-300 ${
        open ? "translate-x-0" : "translate-x-full"
      }`}
    >
      <header className="flex items-start justify-between px-4 py-3">
        <div>
          <p className="text-[11px] font-semibold uppercase tracking-wide text-teal-700">Analytical drawer</p>
          <h2 className="text-base font-semibold text-slate-900">{asset?.name || "Select an NBS zone"}</h2>
          <p className="text-xs text-slate-500">{asset?.nbsType}</p>
        </div>
        <button
          type="button"
          onClick={() => dispatch(setDrawerOpen(false))}
          className="rounded-none p-1 text-slate-500 hover:bg-slate-100"
          aria-label="Close drawer"
        >
          <X className="h-4 w-4" />
        </button>
      </header>

      <div className="flex gap-2 px-4 py-3">
        <button
          type="button"
          onClick={() => dispatch(setScenario("baseline"))}
          className={`flex-1 rounded-none px-3 py-2 text-xs font-semibold ${
            scenario === "baseline" ? "bg-teal-700 text-white" : "bg-slate-100 text-slate-600"
          }`}
        >
          Baseline Climate
        </button>
        <button
          type="button"
          onClick={() => dispatch(setScenario("heatwave"))}
          className={`flex-1 rounded-none px-3 py-2 text-xs font-semibold ${
            scenario === "heatwave" ? "bg-amber-600 text-white" : "bg-slate-100 text-slate-600"
          }`}
        >
          Extreme Heatwave
        </button>
      </div>

      <div className="nbs-scroll h-[calc(100%-116px)] space-y-3 overflow-y-auto px-4 pb-6">
        {status === "loading" ? <Spinner label="Loading analytics" /> : null}
        {status === "failed" ? (
          <ErrorBanner
            message={error}
            onRetry={() => dispatch(fetchAnalytics({ assetId: selectedAssetId, scenario }))}
          />
        ) : null}
        {status === "succeeded" && data ? (
          <>
            <PanelCard title="NDVI & LST (2018–2026)">
              <NdviLstChartPresenter historical={data.historical} />
            </PanelCard>
            <PanelCard title="Forecast comparison">
              <ForecastComparisonPresenter
                historical={data.historical}
                arima={data.forecastArima}
                xgboost={data.forecastXgboost}
                scenario={scenario}
              />
            </PanelCard>
            <PanelCard title="XAI degradation drivers (SHAP %)">
              <XaiDriversPresenter drivers={data.xaiDrivers} />
            </PanelCard>
            {asset ? (
              <PanelCard title="Current biophysical snapshot">
                <dl className="grid grid-cols-2 gap-3 text-sm">
                  <div className="bg-slate-50 p-3">
                    <dt className="text-xs text-slate-500">NDVI</dt>
                    <dd className="font-semibold">{asset.currentMetrics.ndvi}</dd>
                  </div>
                  <div className="bg-slate-50 p-3">
                    <dt className="text-xs text-slate-500">LST</dt>
                    <dd className="font-semibold">{asset.currentMetrics.lst} °C</dd>
                  </div>
                  <div className="bg-slate-50 p-3">
                    <dt className="text-xs text-slate-500">SUHI mitigation</dt>
                    <dd className="font-semibold">{asset.currentMetrics.suhiMitigation} Δ°C</dd>
                  </div>
                  <div className="bg-slate-50 p-3">
                    <dt className="text-xs text-slate-500">Area</dt>
                    <dd className="font-semibold">{asset.areaHa} ha</dd>
                  </div>
                </dl>
              </PanelCard>
            ) : null}
          </>
        ) : null}
      </div>
    </aside>
  );
}
