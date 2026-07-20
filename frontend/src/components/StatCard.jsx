export default function StatCard({ label, value, unit, accent }) {
  return (
    <div className="bg-panel border border-line rounded-xl p-5 flex flex-col gap-1">
      <span className="text-xs font-mono text-muted uppercase tracking-wide">{label}</span>
      <span className="text-3xl font-mono font-bold" style={{ color: accent || '#FFFFFF' }}>
        {value ?? '—'}<span className="text-base text-muted ml-1">{unit}</span>
      </span>
    </div>
  )
}
