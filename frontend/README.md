# Frontend – Epiguard AI

The frontend of Epiguard AI is built using **React**, **Vite**, and **Tailwind CSS**. It provides a responsive dashboard for monitoring live health parameters, ECG analysis, AI predictions, and system alerts.

---

## Features

- Live Health Monitoring Dashboard
- Real-time Heart Rate Display
- SpO₂ Monitoring
- Motion (Accelerometer) Monitoring
- Health Risk Gauge
- Alert Panel
- ECG CSV Upload
- AI-based ECG Classification
- Responsive UI
- REST API Integration

---

## Tech Stack

- React
- Vite
- Tailwind CSS
- Recharts
- Axios

---

## Installation

Install dependencies:

```bash
npm install
```

Run the development server:

```bash
npm run dev
```

Open:

```
http://localhost:5173
```

---

## Dashboard Features

The dashboard displays:

- Heart Rate
- Blood Oxygen (SpO₂)
- Motion Data
- Live Health Risk Score
- Recent Alerts

If no live hardware data is available, the frontend automatically requests simulated readings from the backend, allowing the dashboard to remain functional during demonstrations.

---

## ECG Analysis

The ECG Analysis page allows users to:

- Upload heartbeat CSV files
- Send ECG data to the backend
- Receive AI predictions
- Display classification results

The ECG prediction is performed using the XGBoost model hosted in the backend.

---

## Backend Connection

By default the frontend communicates with:

```
http://localhost:8000
```

To connect to a deployed backend, create a `.env` file:

```env
VITE_API_BASE=https://your-backend-url.com
```

---

## Project Structure

```
frontend/
│
├── src/
│   ├── components/
│   ├── App.jsx
│   ├── api.js
│   ├── main.jsx
│   └── index.css
│
├── package.json
├── vite.config.js
└── tailwind.config.js
```

---

## Future Improvements

- Authentication
- Dark Mode
- Live WebSocket Streaming
- Mobile Optimized Dashboard
- Historical Charts
- User Profile Support

---

## Disclaimer

This interface is developed for educational and research purposes only and should not be used for medical diagnosis.
