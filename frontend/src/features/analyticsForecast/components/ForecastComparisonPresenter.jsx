import { CartesianGrid, Legend, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";

export default function ForecastComparisonPresenter({ historical, arima, xgboost, scenario }) {
  const history = (historical || []).map((row) => ({
    year: row.year,
    Observed: row.sustainabilityScore,
  }));
  const forecastYears = new Set((arima || []).map((row) => row.year));
  const forecast = (arima || []).map((row) => ({
    year: row.year,
    ARIMA: row.sustainabilityScore,
    XGBoost: xgboost?.find((item) => item.year === row.year)?.sustainabilityScore,
  }));
  const data = [...history.filter((row) => !forecastYears.has(row.year)), ...forecast];
  const label = scenario === "heatwave" ? "Extreme Heatwave" : "Baseline Climate";

  return (
    <div>
      <p className="mb-2 text-xs text-slate-500">Sustainability score (%) · {label} · 2027–2030</p>
      <div className="h-52">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={data} margin={{ top: 8, right: 8, left: 0, bottom: 0 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
            <XAxis dataKey="year" tick={{ fontSize: 11 }} />
            <YAxis domain={[0, 100]} tick={{ fontSize: 11 }} />
            <Tooltip />
            <Legend />
            <Line type="monotone" dataKey="Observed" stroke="#334155" strokeWidth={2} dot={false} />
            <Line type="monotone" dataKey="ARIMA" stroke="#d97706" strokeWidth={2} strokeDasharray="4 4" />
            <Line type="monotone" dataKey="XGBoost" stroke="#2563eb" strokeWidth={2} />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
