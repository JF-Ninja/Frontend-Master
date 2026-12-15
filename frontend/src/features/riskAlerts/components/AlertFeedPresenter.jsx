import StatusBadge from "../../../shared/components/StatusBadge.jsx";
import ErrorBanner from "../../../shared/components/ErrorBanner.jsx";
import Spinner from "../../../shared/components/Spinner.jsx";

export default function AlertFeedPresenter({ alerts, status, error, onRetry, onSelect }) {
  return (
    <div className="w-full">
      <div className="mb-2 flex items-center justify-between">
        <p className="text-[11px] font-semibold uppercase tracking-wide text-slate-400">Risk alerts</p>
        {status === "loading" ? <Spinner label="" /> : null}
      </div>
      {status === "failed" ? <ErrorBanner message={error} onRetry={onRetry} /> : null}
      {alerts.length === 0 ? (
        <p className="text-xs text-slate-500">All monitored NBS zones are above the current threshold.</p>
      ) : (
        <ul className="max-h-36 space-y-2 overflow-y-auto nbs-scroll">
          {alerts.map((alert) => (
            <li key={`${alert.assetId}-${alert.riskLevel}`}>
              <button
                type="button"
                onClick={() => onSelect(alert.assetId)}
                className="w-full rounded-none px-2.5 py-2 text-left hover:bg-slate-50"
              >
                <div className="flex items-center justify-between gap-2">
                  <span className="text-xs font-semibold text-slate-800">{alert.assetName}</span>
                  <StatusBadge value={alert.riskLevel} />
                </div>
                <p className="mt-1 text-[11px] leading-snug text-slate-500">{alert.message}</p>
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
