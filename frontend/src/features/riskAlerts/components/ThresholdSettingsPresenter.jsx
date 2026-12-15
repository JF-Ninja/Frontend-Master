export default function ThresholdSettingsPresenter({ threshold, onChange }) {
  return (
    <div className="w-full">
      <div className="mb-1 flex items-center justify-between">
        <p className="text-[11px] font-semibold uppercase tracking-wide text-slate-400">Sustainability threshold</p>
        <span className="text-xs font-semibold text-teal-700">{threshold}%</span>
      </div>
      <input
        type="range"
        min="30"
        max="90"
        step="1"
        value={threshold}
        onChange={(event) => onChange(Number(event.target.value))}
        className="w-full accent-teal-700"
      />
      <p className="mt-1 text-[11px] text-slate-400">Lowering the bar turns more polygons stable; raising it surfaces watch and critical risk.</p>
    </div>
  );
}
