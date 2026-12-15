export default function Spinner({ label = "Loading" }) {
  return (
    <div className="flex items-center gap-2 text-slate-500 text-sm">
      <span className="h-4 w-4 animate-pulse rounded-none bg-teal-700" />
      <span>{label}</span>
    </div>
  );
}
