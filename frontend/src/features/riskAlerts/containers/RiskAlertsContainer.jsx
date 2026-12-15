import { useEffect } from "react";
import { useDispatch, useSelector } from "react-redux";
import { setDrawerOpen } from "../../../app/uiSlice.js";
import { useRiskEvaluator } from "../../../shared/hooks/useRiskEvaluator.js";
import { selectAsset } from "../../nbsCatalog/catalogSlice.js";
import { evaluateAlerts, setLocalAlerts, setThreshold } from "../alertsSlice.js";
import AlertFeedPresenter from "../components/AlertFeedPresenter.jsx";
import ThresholdSettingsPresenter from "../components/ThresholdSettingsPresenter.jsx";

export default function RiskAlertsContainer() {
  const dispatch = useDispatch();
  const assets = useSelector((state) => state.catalog.assets);
  const scenario = useSelector((state) => state.analytics.scenario);
  const { threshold, items, status, error } = useSelector((state) => state.alerts);
  const evaluated = useRiskEvaluator(assets, scenario, threshold);

  useEffect(() => {
    const local = evaluated
      .filter((asset) => asset.riskLevel !== "stable")
      .map((asset) => ({
        assetId: asset.id,
        assetName: asset.name,
        score: asset.riskScore,
        threshold,
        scenario,
        riskLevel: asset.riskLevel,
        message: `${asset.name} sustainability is ${asset.riskScore.toFixed(1)}% versus a ${threshold}% threshold (${scenario}).`,
      }));
    dispatch(setLocalAlerts(local));
  }, [dispatch, evaluated, threshold, scenario]);

  useEffect(() => {
    if (assets.length === 0) {
      return;
    }
    const timer = window.setTimeout(() => {
      dispatch(evaluateAlerts({ threshold, scenario }));
    }, 320);
    return () => window.clearTimeout(timer);
  }, [dispatch, assets.length, threshold, scenario]);

  return (
    <div className="w-full space-y-3">
      <ThresholdSettingsPresenter threshold={threshold} onChange={(value) => dispatch(setThreshold(value))} />
      <AlertFeedPresenter
        alerts={items}
        status={status}
        error={error}
        onRetry={() => dispatch(evaluateAlerts({ threshold, scenario }))}
        onSelect={(assetId) => {
          dispatch(selectAsset(assetId));
          dispatch(setDrawerOpen(true));
        }}
      />
    </div>
  );
}
