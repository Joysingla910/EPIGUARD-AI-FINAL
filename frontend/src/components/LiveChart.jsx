import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts'

function formatTime(ts) {
  return new Date(ts).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' })
}

export default function LiveChart({ readings }) {
  const data = readings.map(r => ({
    time: formatTime(r.timestamp),
    heart_rate: r.heart_rate,
    spo2: r.spo2,
  }))

  return (
    <div className="bg-panel border border-line rounded-xl p-5">
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-sm font-semibold tracking-wide text-white/90">VITALS — LIVE FEED</h3>
        <div className="flex gap-4 text-xs font-mono">
          <span className="flex items-center gap-1.5 text-vital"><span className="w-2 h-2 rounded-full bg-vital inline-block"/> Heart Rate</span>
          <span className="flex items-center gap-1.5 text-alertMed"><span className="w-2 h-2 rounded-full bg-alertMed inline-block"/> SpO2</span>
        </div>
      </div>
      <ResponsiveContainer width="100%" height={260}>
        <LineChart data={data} margin={{ top: 5, right: 10, left: -10, bottom: 0 }}>
          <CartesianGrid strokeDasharray="3 3" stroke="#1E2A3F" />
          <XAxis dataKey="time" stroke="#6C7A93" fontSize={11} tickLine={false} />
          <YAxis stroke="#6C7A93" fontSize={11} tickLine={false} />
          <Tooltip
            contentStyle={{ background: '#111A2B', border: '1px solid #1E2A3F', borderRadius: 8, fontSize: 12 }}
            labelStyle={{ color: '#6C7A93' }}
          />
          <Line type="monotone" dataKey="heart_rate" stroke="#3ED6B5" strokeWidth={2} dot={false} isAnimationActive={false} />
          <Line type="monotone" dataKey="spo2" stroke="#FFB454" strokeWidth={2} dot={false} isAnimationActive={false} />
        </LineChart>
      </ResponsiveContainer>
    </div>
  )
}
