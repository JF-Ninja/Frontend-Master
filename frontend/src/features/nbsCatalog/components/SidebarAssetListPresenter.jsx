import { ChevronLeft, ChevronRight, Leaf } from "lucide-react";
import StatusBadge from "../../../shared/components/StatusBadge.jsx";
import Spinner from "../../../shared/components/Spinner.jsx";
import ErrorBanner from "../../../shared/components/ErrorBanner.jsx";

export default function SidebarAssetListPresenter({
  collapsed,
  onToggle,
  assets,
  selectedAssetId,
  onSelect,
  status,
  error,
  onRetry,
  footer,
}) {
  if (collapsed) {
    return (
      <button
        type="button"
        onClick={onToggle}
        className="absolute left-3 top-1/2 z-[500] flex h-10 w-10 -translate-y-1/2 items-center justify-center rounded-none bg-white shadow-panel"
        aria-label="Expand sidebar"
      >
        <ChevronRight className="h-4 w-4" />
      </button>
    );
  }

  return (
    <aside className="absolute bottom-0 left-0 top-0 z-[500] flex w-[350px] flex-col bg-white shadow-panel">
      <div className="flex w-full items-center justify-between px-4 py-4">
        <div className="flex items-center gap-2">
          <span className="flex h-8 w-8 items-center justify-center rounded-none bg-teal-700 text-white">
            <Leaf className="h-4 w-4" />
          </span>
          <div>
            <p className="text-sm font-semibold text-slate-900">NBS-Pulse</p>
            <p className="text-[11px] text-slate-500">Astana, Kazakhstan</p>
          </div>
        </div>
        <button type="button" onClick={onToggle} className="rounded-none p-1 text-slate-500 hover:bg-slate-100">
          <ChevronLeft className="h-4 w-4" />
        </button>
      </div>

      <div className="nbs-scroll w-full flex-1 overflow-y-auto px-3 pb-4">
        <p className="mb-2 px-1 text-[11px] font-semibold uppercase tracking-wide text-slate-400">NBS catalog</p>
        {status === "loading" ? <Spinner label="Loading parks" /> : null}
        {status === "failed" ? <ErrorBanner message={error} onRetry={onRetry} /> : null}
        <ul className="space-y-1">
          {assets.map((asset) => {
            const active = asset.id === selectedAssetId;
            return (
              <li key={asset.id}>
                <button
                  type="button"
                  onClick={() => onSelect(asset.id)}
                  className={`w-full rounded-none px-3 py-2.5 text-left ${active ? "bg-teal-50 text-teal-900" : "hover:bg-slate-50"}`}
                >
                  <div className="flex items-start justify-between gap-2">
                    <p className="text-sm font-medium text-slate-800">{asset.name}</p>
                    <StatusBadge value={asset.riskLevel} />
                  </div>
                  <p className="mt-1 text-[11px] text-slate-500">
                    Score {asset.riskScore?.toFixed(0)}% · {asset.areaHa} ha
                  </p>
                </button>
              </li>
            );
          })}
        </ul>
      </div>
      {footer ? <div className="w-full px-3 py-3">{footer}</div> : null}
    </aside>
  );
}
