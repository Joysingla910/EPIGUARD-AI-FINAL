# Backend – Epiguard AI

This backend powers the Epiguard AI monitoring platform. It is built with **FastAPI** and provides REST APIs for sensor data ingestion, ECG analysis, risk prediction, alert generation, and database management.

---

## Features

- RESTful API built with FastAPI
- Real-time sensor data ingestion
- ECG heartbeat classification using XGBoost
- Rule-based live health risk estimation
- Alert generation for abnormal readings
- SQLite database for storing readings and alerts
- Interactive Swagger API documentation

---

## Tech Stack

- FastAPI
- Python
- SQLite
- Pandas
- Joblib
- XGBoost
- Uvicorn

---

## Running the Backend

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the server:

```bash
python -m uvicorn main:app --reload
```

---

## API Documentation

After starting the server, open:

```
http://localhost:8000/docs
```

---

## Available Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/readings/` | Store a sensor reading |
| POST | `/readings/simulate` | Generate demo sensor data |
| GET | `/readings/` | Retrieve recent readings |
| GET | `/readings/alerts` | Retrieve generated alerts |
| POST | `/predict/ecg` | Predict ECG heartbeat class |
| GET | `/predict/status` | Check AI model status |

---

## Database

The backend currently uses **SQLite** (`epiguard.db`) for local development.

The database stores:

- Sensor readings
- Generated alerts
- Prediction history

The architecture is designed so SQLite can later be replaced with PostgreSQL without major API changes.

---

## AI Integration

The backend loads the trained **XGBoost ECG classification model** from the `ai-engine/models` directory.

Two prediction modes are available:

- **Live Dashboard**
  - Heart Rate
  - SpO₂
  - Motion
  - Rule-based health risk estimation

- **ECG Analysis**
  - Upload ECG heartbeat CSV
  - XGBoost classification
  - AI prediction returned through REST API

---

## Future Improvements

- PostgreSQL support
- JWT Authentication
- WebSocket live streaming
- ESP32 real-time integration
- Continuous ECG streaming
- Cloud deployment

---

## Disclaimer

This project is intended for educational and research purposes only and must not be used as a medical diagnostic system.
