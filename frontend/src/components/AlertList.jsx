function severityColor(sev) {
  if (sev === 'high') return 'text-alertHigh border-alertHigh/30 bg-alertHigh/10'
  if (sev === 'medium') return 'text-alertMed border-alertMed/30 bg-alertMed/10'
  return 'text-muted border-line bg-white/5'
}

export default function AlertList({ alerts }) {
  return (
    <div className="bg-panel border border-line rounded-xl p-5">
      <h3 className="text-sm font-semibold tracking-wide text-white/90 mb-4">ALERT HISTORY</h3>
      {alerts.length === 0 ? (
        <p className="text-muted text-sm font-mono">No alerts yet — vitals are within normal range.</p>
      ) : (
        <ul className="space-y-2 max-h-64 overflow-y-auto pr-1">
          {alerts.map(a => (
            <li key={a.id} className={`border rounded-lg px-3 py-2 text-sm ${severityColor(a.severity)}`}>
              <div className="flex justify-between items-center">
                <span className="font-mono uppercase text-xs font-semibold">{a.severity}</span>
                <span className="font-mono text-xs opacity-70">
                  {new Date(a.timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' })}
                </span>
              </div>
              <p className="mt-1 text-white/80">{a.message}</p>
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}
