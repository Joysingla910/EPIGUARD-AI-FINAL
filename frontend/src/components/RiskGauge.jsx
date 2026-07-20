export default function RiskGauge({ score }) {
  const pct = Math.round((score ?? 0) * 100)
  const level = pct >= 80 ? 'HIGH' : pct >= 50 ? 'MEDIUM' : 'LOW'
  const color = pct >= 80 ? '#FF5D5D' : pct >= 50 ? '#FFB454' : '#3ED6B5'

  return (
    <div className="bg-panel border border-line rounded-xl p-5 flex flex-col items-center justify-center">
      <h3 className="text-sm font-semibold tracking-wide text-white/90 self-start mb-4">RISK SCORE</h3>
      <div className="relative w-36 h-36">
        <svg viewBox="0 0 120 120" className="w-full h-full -rotate-90">
          <circle cx="60" cy="60" r="52" stroke="#1E2A3F" strokeWidth="10" fill="none" />
          <circle
            cx="60" cy="60" r="52"
            stroke={color}
            strokeWidth="10"
            fill="none"
            strokeLinecap="round"
            strokeDasharray={2 * Math.PI * 52}
            strokeDashoffset={2 * Math.PI * 52 * (1 - pct / 100)}
            style={{ transition: 'stroke-dashoffset 0.6s ease' }}
          />
        </svg>
        <div className="absolute inset-0 flex flex-col items-center justify-center">
          <span className="text-3xl font-mono font-bold text-white">{pct}</span>
          <span className="text-xs font-mono" style={{ color }}>{level}</span>
        </div>
      </div>
    </div>
  )
}
