export default function ErrorBanner({ message, onRetry }) {
  return (
    <div className="rounded-none bg-red-50 px-3 py-2 text-sm text-red-800">
      <p className="font-medium">Request failed</p>
      <p className="mt-0.5 text-red-700">{message || "Unexpected error"}</p>
      {onRetry ? (
        <button
          type="button"
          onClick={onRetry}
          className="mt-2 rounded-none bg-white px-2.5 py-1 text-xs font-semibold text-red-700 hover:bg-red-100"
        >
          Retry
        </button>
      ) : null}
    </div>
  );
}
