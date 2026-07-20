import { useEffect, useRef, useState } from 'react'
import LiveChart from './components/LiveChart'
import RiskGauge from './components/RiskGauge'
import AlertList from './components/AlertList'
import StatCard from './components/StatCard'
import { fetchReadings, fetchAlerts, simulateReading } from './api'
import ECGAnalysis from "./components/ECGAnalysis"

export default function App() {
  const [readings, setReadings] = useState([])
  const [alerts, setAlerts] = useState([])
  const [connected, setConnected] = useState(false)
  const [demoMode, setDemoMode] = useState(false)

  const lastRealTimestamp = useRef(null)
  const lastSeenId = useRef(null)

  const latest = readings[readings.length - 1]

  async function poll() {
    try {
      const data = await fetchReadings(50)
      setConnected(true)
      setReadings(data)

      const newestId = data.length > 0 ? data[data.length - 1].id : null

      if (newestId !== null && newestId !== lastSeenId.current) {
        lastSeenId.current = newestId
        lastRealTimestamp.current = Date.now()
      }

      const alertData = await fetchAlerts(10)
      setAlerts(alertData)

      const idle =
        !lastRealTimestamp.current ||
        Date.now() - lastRealTimestamp.current > 5000

      setDemoMode(idle)

      if (idle) {
        await simulateReading()
      }
    } catch (e) {
      setConnected(false)
    }
  }

  useEffect(() => {
    poll()
    const interval = setInterval(poll, 2000)
    return () => clearInterval(interval)
  }, [])

  return (
    <div className="min-h-screen text-white px-6 py-8 md:px-12 lg:px-20">

      <header className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-8">
        <div>
          <div className="flex items-center gap-3">
            <svg width="28" height="28" viewBox="0 0 24 24" fill="none">
              <path
                className="ecg-path"
                d="M2 12h4l2-8 4 16 3-12 2 4h5"
                stroke="#3ED6B5"
                strokeWidth="1.8"
                strokeLinecap="round"
                strokeLinejoin="round"
              />
            </svg>

            <h1 className="text-xl font-bold tracking-tight">
              Epiguard AI
            </h1>
          </div>

          <p className="text-muted text-sm mt-1 font-mono">
            Real-time seizure & cardiac risk monitoring
          </p>
        </div>

        <div className="flex items-center gap-3">
          <span
            className={`w-2.5 h-2.5 rounded-full ${
              connected ? 'bg-vital' : 'bg-alertHigh'
            }`}
          />

          <span className="text-sm font-mono text-muted">
            {connected
              ? demoMode
                ? 'Demo mode (simulated data)'
                : 'Live — hardware connected'
              : 'Backend unreachable'}
          </span>
        </div>
      </header>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-5 mb-5">
        <StatCard
          label="Heart Rate"
          value={latest?.heart_rate}
          unit="bpm"
          accent="#3ED6B5"
        />

        <StatCard
          label="SpO2"
          value={latest?.spo2}
          unit="%"
          accent="#FFB454"
        />

        <StatCard
          label="Motion"
          value={
            latest
              ? Math.sqrt(
                  latest.accel_x ** 2 +
                  latest.accel_y ** 2 +
                  latest.accel_z ** 2
                ).toFixed(1)
              : null
          }
          unit="m/s²"
          accent="#6C7A93"
        />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-5">
        <div className="lg:col-span-2">
          <LiveChart readings={readings} />
        </div>

        <RiskGauge score={latest?.risk_score} />
      </div>

      <div className="mt-5">
        <AlertList alerts={alerts} />
      </div>

      {/* ================= ECG AI Analysis ================= */}

      <div className="mt-8">
        <ECGAnalysis />
      </div>

      <footer className="text-center text-muted text-xs font-mono mt-10 opacity-60">
        Epiguard AI Platform — College Capstone Project
      </footer>

    </div>
  )
}