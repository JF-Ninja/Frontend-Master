const TONES = {
  stable: "bg-emerald-50 text-emerald-800",
  watch: "bg-amber-50 text-amber-800",
  critical: "bg-red-50 text-red-700",
  loading: "bg-slate-100 text-slate-600",
  succeeded: "bg-emerald-50 text-emerald-800",
  failed: "bg-red-50 text-red-700",
  idle: "bg-slate-100 text-slate-600",
};

export default function StatusBadge({ value, label }) {
  const tone = TONES[value] || TONES.idle;
  return (
    <span className={`inline-flex items-center rounded-none px-2 py-0.5 text-[11px] font-semibold uppercase tracking-wide ${tone}`}>
      {label || value}
    </span>
  );
}
