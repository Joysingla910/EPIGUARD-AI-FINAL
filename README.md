# EPIGUARD AI

**An end-to-end healthcare monitoring prototype combining wearable sensors, real-time monitoring, backend APIs, ECG arrhythmia classification and an interactive dashboard.**

> EPIGUARD AI is an academic engineering prototype and is not intended for clinical diagnosis or medical decision-making.

---

## Project Overview

EPIGUARD AI combines hardware, software and machine learning into one healthcare monitoring platform.

The project currently contains two major modules:

1. **Live Vital Monitoring**
   - Heart Rate
   - SpO₂
   - Motion and acceleration
   - Rule-based risk score
   - Live charts and alerts

2. **ECG Arrhythmia Analysis**
   - ECG CSV upload
   - 187-sample ECG beat processing
   - XGBoost-based beat classification
   - Prediction confidence
   - Normal and abnormal beat summary
   - Overall risk level and recommendations

The existing wearable prototype does not currently capture ECG signals. Therefore, live sensor monitoring and ECG analysis are implemented as separate modules.

---

## Why This Project Is Different

Many student projects focus only on hardware, only on machine learning, or only on frontend development.

EPIGUARD AI combines:

```text
Wearable Hardware
        +
FastAPI Backend
        +
Database Storage
        +
Machine Learning
        +
React Dashboard
```

The project includes a physical PCB prototype and a software platform designed for future real-time hardware integration.

---

## Current System Architecture

```text
                    EPIGUARD AI
                          │
          ┌───────────────┴───────────────┐
          │                               │
          ▼                               ▼
 Live Vital Monitoring              ECG AI Analysis
          │                               │
          ▼                               ▼
Heart Rate + SpO₂ + Motion          ECG CSV Upload
          │                               │
          ▼                               ▼
 Rule-Based Risk Engine          187 ECG Samples per Beat
          │                               │
          ▼                               ▼
     FastAPI Backend                 XGBoost Model
          │                               │
          └───────────────┬───────────────┘
                          ▼
                    React Dashboard
                          │
                          ▼
              Charts, Alerts and Reports
```

Detailed architecture documentation is available in:

[`docs/architecture.md`](docs/architecture.md)

---

## Hardware Prototype

The current hardware prototype includes:

- **ESP32** — microcontroller and communication layer
- **MAX30102** — Heart Rate and SpO₂ sensing
- **MPU6050** — acceleration and motion sensing
- **Custom PCB prototype**

The hardware is intended to send sensor readings to the same FastAPI backend used by the current dashboard.

### Current Hardware Capabilities

```text
MAX30102
   ├── Heart Rate
   └── SpO₂

MPU6050
   ├── Acceleration X
   ├── Acceleration Y
   └── Acceleration Z

ESP32
   └── Sensor acquisition and data transmission
```

## Hardware Images

### PCB Front View

![PCB Front View](screenshots/pcb-front.png)

### PCB Back View

![PCB Back View](screenshots/pcb-back.png)

### Angled View

![PCB Angled View](screenshots/pcb-front2.png)

### PCB Close-up

![PCB Close-up](screenshots/pcb-magnified.png)

### Side View

![PCB Side View](screenshots/pcb-side.png)

---

### Side View

![PCB Side View](screenshots/pcb-side.png)
```

---

## Current Live Monitoring Flow

The current software can be demonstrated without carrying the physical hardware.

A simulation endpoint generates sample Heart Rate, SpO₂ and accelerometer readings.

```text
Simulated Sensor Data
        │
        ▼
FastAPI Backend
        │
        ├── Motion magnitude calculation
        ├── Rule-based risk score
        ├── Database storage
        └── Alert generation
        │
        ▼
React Dashboard
        │
        ├── Vital statistics
        ├── Live charts
        ├── Risk gauge
        └── Alert history
```

The simulation is used only for demonstration and is not presented as real patient data.

---

## ECG AI Module

The ECG analysis module uses an XGBoost classifier trained on the MIT-BIH Arrhythmia Dataset.

### What Are the 187 Inputs?

The model does not use 187 different sensors.

Each input row represents one ECG heartbeat using:

```text
187 ECG amplitude samples
```

Example:

```text
One ECG beat
→ 187 waveform values
→ XGBoost model
→ ECG beat class
```

If the uploaded dataset contains 188 columns, the last column is treated as the class label and removed before prediction.

---

## ECG Prediction Flow

```text
ECG CSV Upload
        │
        ▼
FastAPI Backend
        │
        ▼
CSV Validation and Preprocessing
        │
        ▼
187 ECG Samples per Beat
        │
        ▼
XGBoost Classifier
        │
        ├── Beat prediction
        └── Confidence score
        │
        ▼
ECG Summary
        │
        ├── Total beats
        ├── Normal beats
        ├── Abnormal beats
        ├── Overall status
        └── Risk level
        │
        ▼
React Dashboard
```

---

## ECG Beat Classes

| Class | ECG Beat Category |
|------:|-------------------|
| 0 | Normal Beat |
| 1 | Supraventricular Beat |
| 2 | Ventricular Beat |
| 3 | Fusion Beat |
| 4 | Unknown Beat |

---

## Main Features

- Real-time style Heart Rate monitoring
- SpO₂ monitoring
- Motion and accelerometer monitoring
- Rule-based live health risk score
- Live charts and health statistics
- Alert generation and alert history
- ECG CSV upload
- Beat-by-beat arrhythmia classification
- Prediction confidence percentage
- Normal and abnormal beat count
- Overall ECG status
- Dynamic risk recommendations
- Model status API
- Hardware-ready backend architecture

---

## Technology Stack

### Hardware

- ESP32
- MAX30102
- MPU6050
- Custom PCB

### Frontend

- React
- Vite
- Tailwind CSS

### Backend

- Python
- FastAPI
- Pandas
- Joblib

### Machine Learning

- XGBoost
- Random Forest experimentation
- Scikit-learn
- NumPy
- Pandas

### Database

- SQLite for the current MVP

### Dataset

- MIT-BIH Arrhythmia Dataset
- 187 ECG signal samples per heartbeat
- 5 ECG beat classes

---

## Model Performance

The trained ECG model achieved approximately **97.47% test accuracy** on the current MIT-BIH test split.

Accuracy alone is not sufficient for medical classification because the dataset is imbalanced. Therefore, class-wise precision, recall, F1-score and the confusion matrix should also be considered.

> The model is an academic prototype and has not been clinically validated.

---

## Project Screenshots

### Live Monitoring Dashboard

![Live Monitoring Dashboard](screenshots/dashboard.png)

### ECG Upload and Analysis

![ECG Upload](screenshots/ecg-upload.png)

### ECG Prediction Report

![ECG Report](screenshots/ecg-report.png)

### Confusion Matrix

![Confusion Matrix](screenshots/confusion-matrix.png)

### Feature Importance

![Feature Importance](screenshots/feature-importance.png)

---

## API Endpoints

```text
GET  /health
GET  /readings
GET  /readings/alerts
POST /readings/simulate
POST /predict/ecg
GET  /predict/status
```

---

## Project Structure

```text
EPIGUARD-AI/
│
├── ai-engine/
│   ├── datasets/
│   ├── models/
│   ├── plots/
│   ├── results/
│   └── training scripts
│
├── backend/
│   ├── routers/
│   ├── database configuration
│   ├── models
│   └── main.py
│
├── frontend/
│   ├── src/
│   ├── components/
│   └── package.json
│
├── hardware/
│   ├── firmware
│   └── serial bridge
│
├── docs/
│   └── architecture.md
│
├── screenshots/
├── tests/
├── requirements.txt
└── README.md
```

---

## Local Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Joysingla910/EPIGUARD-AI.git
cd EPIGUARD-AI
```

### 2. Create a Python Virtual Environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the Backend

Run from the project root:

```bash
python -m uvicorn backend.main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Start the Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend:

```text
http://localhost:5173
```

---

## Future ECG Hardware Integration

A future version can integrate an ECG sensor such as AD8232 or ADS1292R.

The ECG sensor will produce a continuous raw waveform. It will not directly output 187 features.

The future processing pipeline will be:

```text
ECG Sensor
        │
        ▼
Continuous ECG Waveform
        │
        ▼
ESP32
        │
        ▼
Signal Transmission
        │
        ▼
Noise Filtering
        │
        ▼
R-Peak Detection
        │
        ▼
Heartbeat Segmentation
        │
        ▼
Resampling or Padding
        │
        ▼
187 Samples per Beat
        │
        ▼
XGBoost Model
        │
        ▼
Real-Time Arrhythmia Prediction
        │
        ▼
Dashboard Alert
```

This signal-processing layer will convert raw ECG waveforms into the same input format used during model training.

---

## Planned Improvements

- Connect the physical ESP32 hardware to the backend
- Add live Wi-Fi sensor transmission
- Add an ECG sensor to the wearable prototype
- Implement ECG filtering and R-peak detection
- Implement live heartbeat segmentation
- Add SHAP-based prediction explanations
- Add JWT authentication
- Add patient, doctor and caregiver roles
- Store prediction history
- Generate downloadable ECG reports
- Add email and SMS alerts
- Dockerize the application
- Deploy the frontend and backend
- Migrate from SQLite to PostgreSQL
- Add automated testing and CI/CD

---

## Current Limitations

- Hardware is not continuously connected to the backend
- Live dashboard readings can currently be simulated
- Current PCB does not capture ECG waveforms
- ECG analysis requires CSV upload
- Real-time ECG segmentation is not implemented
- Authentication and role-based access are not implemented
- The model has not been clinically validated
- Risk thresholds are demonstration rules, not medical guidelines
- The project is currently designed as a single-user prototype

---

## Medical Disclaimer

EPIGUARD AI is an academic and engineering prototype.

It is not:

- A certified medical device
- A replacement for professional medical advice
- A clinically validated diagnostic system
- Intended for real-world patient treatment decisions

---

## Author

**Joy Singla**  
B.E. Electronics and Communication Engineering  
Punjab Engineering College, Chandigarh

GitHub: [Joysingla910](https://github.com/Joysingla910)

---

## License

This project is intended for academic, educational and portfolio purposes.
