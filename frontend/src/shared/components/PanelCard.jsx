export default function PanelCard({ title, action, children, className = "" }) {
  return (
    <section className={`rounded-none bg-white shadow-panel ${className}`}>
      {(title || action) && (
        <header className="flex items-center justify-between gap-3 px-4 py-2.5">
          {title ? <h3 className="text-sm font-semibold text-slate-800">{title}</h3> : <span />}
          {action}
        </header>
      )}
      <div className="p-4">{children}</div>
    </section>
  );
}
