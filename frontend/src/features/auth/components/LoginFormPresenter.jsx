export default function LoginFormPresenter({
  mode,
  onModeChange,
  name,
  email,
  password,
  city,
  onNameChange,
  onEmailChange,
  onPasswordChange,
  onCityChange,
  onSubmit,
  onClose,
  status,
  error,
  onRetry,
}) {
  const isRegister = mode === "register";

  return (
    <div className="fixed inset-0 z-[900] flex items-center justify-center bg-slate-900/40 px-4" role="dialog" aria-modal="true" aria-label="Authentication">
      <div className="w-full max-w-md rounded-none bg-white p-6 shadow-panel">
        <div className="flex items-start justify-between gap-4">
          <div>
            <p className="text-xs font-semibold uppercase tracking-[0.18em] text-teal-700">Astana · Smart City GIS</p>
            <h1 className="mt-2 text-2xl font-semibold text-slate-900">NBS-Pulse</h1>
            <p className="mt-2 text-sm text-slate-500">Access your NBS monitoring workspace and urban sustainability analytics.</p>
          </div>
          <button type="button" onClick={onClose} className="rounded-none px-2 py-1 text-sm text-slate-500 hover:bg-slate-100" aria-label="Close authentication dialog">
            Close
          </button>
        </div>

        <div className="mt-6 grid grid-cols-2">
          <button
            type="button"
            onClick={() => onModeChange("login")}
            className={`rounded-none px-3 py-2 text-sm font-semibold ${!isRegister ? "bg-teal-700 text-white" : "bg-slate-100 text-slate-600"}`}
          >
            Sign In
          </button>
          <button
            type="button"
            onClick={() => onModeChange("register")}
            className={`rounded-none px-3 py-2 text-sm font-semibold ${isRegister ? "bg-teal-700 text-white" : "bg-slate-100 text-slate-600"}`}
          >
            Register
          </button>
        </div>

        <form className="mt-5 space-y-4" onSubmit={onSubmit}>
          {isRegister ? (
            <label className="block text-sm font-medium text-slate-700">
              Name
              <input type="text" value={name} onChange={(event) => onNameChange(event.target.value)} className="mt-1 w-full rounded-none bg-slate-100 px-3 py-2 text-sm outline-none" autoComplete="name" required />
            </label>
          ) : null}
          <label className="block text-sm font-medium text-slate-700">
            Email
            <input type="email" value={email} onChange={(event) => onEmailChange(event.target.value)} className="mt-1 w-full rounded-none bg-slate-100 px-3 py-2 text-sm outline-none" autoComplete="username" required />
          </label>
          <label className="block text-sm font-medium text-slate-700">
            Password
            <input type="password" value={password} onChange={(event) => onPasswordChange(event.target.value)} className="mt-1 w-full rounded-none bg-slate-100 px-3 py-2 text-sm outline-none" autoComplete={isRegister ? "new-password" : "current-password"} minLength={6} required />
          </label>
          {isRegister ? (
            <label className="block text-sm font-medium text-slate-700">
              City
              <input type="text" value={city} onChange={(event) => onCityChange(event.target.value)} className="mt-1 w-full rounded-none bg-slate-100 px-3 py-2 text-sm outline-none" autoComplete="address-level2" required />
            </label>
          ) : null}
          {status === "failed" ? (
            <div className="rounded-none bg-red-50 px-3 py-2 text-sm text-red-700">
              <p>{error || "Authentication failed"}</p>
              <button type="button" onClick={onRetry} className="mt-2 rounded-none bg-white px-2 py-1 text-xs font-semibold text-red-700 hover:bg-red-100">
                Retry
              </button>
            </div>
          ) : null}
          <button type="submit" disabled={status === "loading"} className="w-full rounded-none bg-teal-700 px-4 py-2.5 text-sm font-semibold text-white hover:bg-teal-800 disabled:opacity-60">
            {status === "loading" ? (isRegister ? "Creating account…" : "Signing in…") : isRegister ? "Create account" : "Enter workspace"}
          </button>
        </form>
        {!isRegister ? <p className="mt-4 text-xs text-slate-400">Demo: researcher@aitu.edu.kz / astana2026</p> : null}
      </div>
    </div>
  );
}
