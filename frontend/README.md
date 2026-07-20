# Frontend — Epiguard AI Dashboard

React + Vite + Tailwind + Recharts dashboard showing live vitals, risk score, and alerts.

## Run
```bash
npm install
npm run dev
```
Open http://localhost:5173

## Notes
- Polls the backend every 2 seconds for the latest readings + alerts.
- If no real hardware has sent data in the last 30 seconds, it automatically triggers
  the backend's `/readings/simulate` endpoint so the dashboard always has something
  to show — useful for demos/interviews without carrying the hardware around.
- To point at a deployed backend instead of localhost, set `VITE_API_BASE` in a
  `.env` file (e.g. `VITE_API_BASE=https://your-backend.onrender.com`).
