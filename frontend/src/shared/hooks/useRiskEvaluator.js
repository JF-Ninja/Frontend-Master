import { useMemo } from "react";

export const RISK_COLORS = {
  stable: "#15803d",
  watch: "#d97706",
  critical: "#dc2626",
};

export function scoreForScenario(asset, scenario) {
  if (!asset?.currentMetrics) {
    return 0;
  }
  if (scenario === "heatwave") {
    return asset.currentMetrics.sustainabilityScoreHeatwave;
  }
  return asset.currentMetrics.sustainabilityScore;
}

export function riskLevelForScore(score, threshold) {
  if (score >= threshold) {
    return "stable";
  }
  if (score >= threshold - 12) {
    return "watch";
  }
  return "critical";
}


export function useRiskEvaluator(assets, scenario, threshold) {
  return useMemo(() => {
    return (assets || []).map((asset) => {
      const riskScore = scoreForScenario(asset, scenario);
      const riskLevel = riskLevelForScore(riskScore, threshold);
      return { ...asset, riskScore, riskLevel };
    });
  }, [assets, scenario, threshold]);
}
