export default function ProfileSidebarItemPresenter({ user, onLogout, onOpenAuth }) {
  return (
    <div className="w-full rounded-none bg-slate-50 px-3 py-3">
      {user ? (
        <>
          <p className="text-sm font-semibold text-slate-800">{user.name}</p>
          <p className="truncate text-xs text-slate-500">{user.email}</p>
          <p className="mt-1 text-[11px] uppercase tracking-wide text-teal-700">City: {user.city}</p>
          <button type="button" onClick={onLogout} className="mt-2 w-full rounded-none bg-white px-2 py-1 text-xs font-semibold text-slate-600 hover:bg-slate-100">
            Sign out
          </button>
        </>
      ) : (
        <>
          <p className="text-sm font-semibold text-slate-800">Guest workspace</p>
          <p className="mt-1 text-xs text-slate-500">Sign in to save your analyst session.</p>
          <div className="mt-2 flex gap-2">
            <button type="button" onClick={() => onOpenAuth("login")} className="w-full rounded-none bg-teal-700 px-2.5 py-1.5 text-xs font-semibold text-white hover:bg-teal-800">
              Sign in
            </button>
            <button type="button" onClick={() => onOpenAuth("register")} className="w-full rounded-none bg-white px-2.5 py-1.5 text-xs font-semibold text-slate-700 hover:bg-slate-100">
              Register
            </button>
          </div>
        </>
      )}
    </div>
  );
}
