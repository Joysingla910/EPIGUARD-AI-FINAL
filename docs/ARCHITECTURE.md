# EPIGUARD AI — System Architecture

## 1. Project Overview

EPIGUARD AI is an end-to-end healthcare monitoring platform that combines:

- Wearable hardware sensing
- Real-time vital-sign monitoring
- FastAPI backend services
- Database storage
- Rule-based live risk assessment
- ECG arrhythmia detection using Machine Learning
- React-based monitoring dashboard

The project currently contains two connected software workflows:

1. **Live Vital Monitoring**
   - Heart Rate
   - SpO₂
   - Motion/Acceleration
   - Risk Score
   - Alerts

2. **ECG Arrhythmia Analysis**
   - ECG CSV Upload
   - 187-sample ECG beat input
   - XGBoost prediction
   - Beat classification
   - Confidence score
   - Overall ECG status
   - Risk recommendations

The current wearable hardware and ECG AI module are separate because the existing hardware prototype does not yet contain an ECG sensor.

---

# 2. High-Level Architecture

```text
                         EPIGUARD AI
                               │
             ┌─────────────────┴─────────────────┐
             │                                   │
             ▼                                   ▼
   LIVE VITAL MONITORING                  ECG AI ANALYSIS
             │                                   │
             ▼                                   ▼
 Heart Rate + SpO₂ + Motion               ECG CSV Upload
             │                                   │
             ▼                                   ▼
   Rule-Based Risk Score              187 ECG Samples per Beat
             │                                   │
             ▼                                   ▼
       FastAPI Backend                    XGBoost Model
             │                                   │
             └─────────────────┬─────────────────┘
                               ▼
                         Database Storage
                               │
                               ▼
                         React Dashboard
                               │
                               ▼
                Live Charts + Alerts + Reports
```

---

# 3. Current Hardware Prototype

The existing hardware prototype contains:

- **ESP32**
  - Main microcontroller
  - Reads sensor values
  - Can transmit data using Serial or Wi-Fi

- **MAX30102**
  - Heart Rate sensing
  - SpO₂ sensing

- **MPU6050**
  - Accelerometer data
  - Motion detection
  - Movement intensity monitoring

The PCB prototype demonstrates that the project is not only a software simulation. It has a physical wearable sensing component that can be integrated with the backend.

Current hardware capabilities:

```text
MAX30102
   ├── Heart Rate
   └── SpO₂

MPU6050
   ├── Acceleration X
   ├── Acceleration Y
   └── Acceleration Z

ESP32
   └── Reads and transmits sensor data
```

---

# 4. Current Software Implementation

The current software version can run without the physical hardware.

To make the system demoable during interviews and presentations, a simulation endpoint generates sensor values.

Current implemented flow:

```text
Simulated Sensor Reading
        │
        ▼
POST /readings/simulate
        │
        ▼
FastAPI Backend
        │
        ├── Validates sensor values
        ├── Calculates motion magnitude
        ├── Calculates rule-based risk score
        ├── Stores the reading
        └── Generates an alert when required
        │
        ▼
Database
        │
        ▼
React Dashboard
        │
        ├── Heart Rate Card
        ├── SpO₂ Card
        ├── Motion Card
        ├── Risk Gauge
        ├── Live Chart
        └── Alert History
```

The simulation endpoint is not presented as real patient data. It is used only to demonstrate the complete software flow when the physical PCB is not connected.

---

# 5. Live Vital Monitoring Flow

## 5.1 Sensor Inputs

The live monitoring module works with five raw values:

- Heart Rate
- SpO₂
- Accelerometer X
- Accelerometer Y
- Accelerometer Z

The backend calculates motion magnitude using:

```text
motion_magnitude =
sqrt(accel_x² + accel_y² + accel_z²)
```

## 5.2 Rule-Based Risk Score

The live dashboard does not use the ECG XGBoost model.

A rule-based risk score is used because the live hardware currently produces only:

- Heart Rate
- SpO₂
- Motion

Example risk conditions include:

- Very high or very low Heart Rate
- Low SpO₂
- Excessive motion

The risk score is limited between:

```text
0.0 to 1.0
```

Possible interpretation:

```text
Low Risk       → Normal monitoring
Medium Risk    → Warning condition
High Risk      → Critical alert
```

This rule-based approach is intentionally separate from ECG classification because the two modules use different input data.

---

# 6. Current ECG AI Module

The ECG analysis module uses a trained XGBoost classifier.

## 6.1 Dataset

The model is trained using the MIT-BIH Arrhythmia Dataset.

Each ECG beat contains:

```text
187 ECG signal samples
```

The dataset may contain one additional column representing the class label, making a total of 188 columns during training.

```text
Columns 1–187  → ECG signal samples
Column 188     → ECG beat label
```

During prediction, only the first 187 columns are passed to the model.

---

## 6.2 Meaning of the 187 Inputs

The 187 inputs are not 187 different hardware sensors.

They represent 187 amplitude values from one segmented ECG heartbeat waveform.

Example:

```text
One ECG Beat

[0.021, 0.025, 0.030, 0.041, ..., 0.012]

Total values = 187
```

The XGBoost model analyzes the shape and pattern of these values to classify the ECG beat.

---

## 6.3 ECG Prediction Flow

```text
User Uploads ECG CSV
        │
        ▼
FastAPI receives file
        │
        ▼
Pandas reads CSV
        │
        ▼
Label column removed if present
        │
        ▼
187 ECG samples selected
        │
        ▼
XGBoost Model
        │
        ├── Beat class prediction
        └── Prediction confidence
        │
        ▼
Backend ECG Summary
        │
        ├── Total Beats
        ├── Normal Beats
        ├── Abnormal Beats
        ├── Overall Status
        └── Risk Level
        │
        ▼
React ECG Analysis Dashboard
```

---

# 7. ECG Beat Classes

The model predicts five ECG beat categories:

```text
Class 0 → Normal Beat

Class 1 → Supraventricular Beat

Class 2 → Ventricular Beat

Class 3 → Fusion Beat

Class 4 → Unknown Beat
```

The output for every ECG beat contains:

- Sample number
- Predicted class
- Confidence percentage

Example:

```json
{
  "sample": 1,
  "prediction": 0,
  "confidence": 99.21
}
```

---

# 8. ECG Overall Risk Calculation

After predicting all ECG beats, the backend calculates:

- Number of normal beats
- Number of abnormal beats
- Percentage of abnormal beats

Current ECG summary logic:

```text
No abnormal beats
    → Normal ECG
    → Low Risk

Abnormal beats up to approximately 10%
    → Minor Arrhythmia Detected
    → Medium Risk

Abnormal beats above approximately 10%
    → Abnormal ECG
    → High Risk
```

This risk summary is a project-level decision-support output and must not be treated as a medical diagnosis.

---

# 9. Backend Architecture

The backend is built using FastAPI.

Main responsibilities:

- Receive sensor readings
- Generate simulated readings
- Store monitoring data
- Calculate live risk scores
- Generate alerts
- Receive ECG CSV files
- Load the trained XGBoost model
- Run ECG predictions
- Return structured JSON responses
- Provide data to the React frontend

Important endpoints include:

```text
GET  /health
GET  /readings
GET  /readings/alerts
POST /readings/simulate
POST /predict/ecg
GET  /predict/status
```

---

# 10. Database Layer

The project uses SQLite for the current MVP.

SQLite was selected because:

- It requires no separate database server
- It is simple to configure
- It is suitable for a single-user demonstration
- It keeps the project easy to run on another laptop
- It can later be replaced with PostgreSQL

Stored information may include:

- Heart Rate
- SpO₂
- Accelerometer values
- Motion magnitude
- Risk score
- Timestamp
- Alert level
- Alert message

For a production deployment, PostgreSQL would be more appropriate for:

- Multiple users
- Patient records
- Doctor accounts
- Concurrent requests
- Long-term monitoring history

---

# 11. Frontend Architecture

The frontend is built using:

- React
- Vite
- Tailwind CSS

The dashboard communicates with the FastAPI backend using HTTP API requests.

Main frontend components include:

```text
StatCard
   ├── Heart Rate
   ├── SpO₂
   └── Motion

LiveChart
   └── Displays changing sensor readings

RiskGauge
   └── Displays current risk score

AlertList
   └── Displays recent alerts

ECGAnalysis
   ├── CSV upload
   ├── Prediction summary
   ├── Beat classification
   ├── Risk level
   └── Recommendations
```

The dashboard periodically fetches recent readings and alerts to simulate real-time monitoring.

---

# 12. Current System Flow

## 12.1 Current Live Dashboard Flow

```text
Simulated Heart Rate, SpO₂ and Motion
        │
        ▼
FastAPI Backend
        │
        ▼
Rule-Based Risk Calculation
        │
        ▼
SQLite Database
        │
        ▼
React Dashboard
        │
        ▼
Live Values + Charts + Alerts
```

## 12.2 Current ECG Analysis Flow

```text
MIT-BIH Formatted ECG CSV
        │
        ▼
FastAPI Backend
        │
        ▼
187 ECG Samples
        │
        ▼
XGBoost Model
        │
        ▼
Beat Classification
        │
        ▼
Confidence + ECG Summary
        │
        ▼
React Dashboard
```

---

# 13. Future Hardware Integration

After connecting the physical hardware, simulated values will be replaced by real sensor readings.

Future live hardware flow:

```text
MAX30102 + MPU6050
        │
        ▼
ESP32
        │
        ▼
Serial or Wi-Fi Communication
        │
        ▼
FastAPI Backend
        │
        ├── Store reading
        ├── Calculate motion magnitude
        ├── Calculate risk
        └── Generate alert
        │
        ▼
React Dashboard
```

The current backend API structure can already accept the same type of sensor readings. Therefore, the frontend and backend do not require a complete redesign when physical sensor integration is completed.

---

# 14. Future ECG Sensor Integration

The current PCB does not capture raw ECG signals.

A future version can integrate an ECG sensor such as:

- AD8232
- ADS1292R

The ECG sensor will not directly provide 187 features.

It will produce a continuous raw ECG waveform.

The required processing pipeline will be:

```text
ECG Sensor
        │
        ▼
Continuous Raw ECG Signal
        │
        ▼
ESP32
        │
        ▼
Signal Transmission
        │
        ▼
FastAPI / Signal Processing Layer
        │
        ├── Noise filtering
        ├── Baseline correction
        ├── R-peak detection
        ├── Heartbeat segmentation
        └── Resampling or padding
        │
        ▼
187 ECG Samples per Beat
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

---

# 15. How Live ECG Will Become Compatible with the Model

The model expects one ECG beat represented using 187 values.

A future ECG sensor will continuously produce a signal such as:

```text
time → voltage
```

To use this signal with the current XGBoost model, the following steps will be required:

1. Capture the continuous ECG waveform
2. Remove noise from the signal
3. Detect R-peaks
4. Divide the signal into individual heartbeats
5. Normalize every heartbeat
6. Resample or pad each heartbeat to 187 values
7. Pass the resulting 187-value vector to XGBoost
8. Display the prediction on the dashboard

Therefore, the future hardware pipeline can use the current model, but only after adding the required signal-processing layer.

---

# 16. Why the Hardware and ECG Model are Currently Separate

The existing wearable hardware measures:

- Heart Rate
- SpO₂
- Motion

The ECG AI model requires:

- A complete ECG heartbeat waveform
- 187 signal samples for every beat

Heart Rate, SpO₂ and Motion values cannot be converted directly into the 187 ECG inputs.

For this reason:

```text
Live Sensor Monitoring
and
ECG Arrhythmia Classification
```

are currently implemented as two separate modules.

This separation is technically honest and prevents incorrect claims about the current system.

---

# 17. Design Decisions

## Rule-Based Model for Live Monitoring

A simple rule-based method is used because only a small number of vital-sign inputs are currently available.

Using the ECG model for these values would be technically incorrect because the ECG model expects a different input format.

## XGBoost for ECG Classification

XGBoost was selected because:

- It performs well on structured numerical data
- It supports multi-class classification
- It provides prediction probabilities
- It is faster to train than many deep-learning models
- It is easy to deploy using Joblib and FastAPI
- It is explainable during technical interviews

## SQLite for MVP

SQLite keeps the project portable and easy to demonstrate.

## Simulation Endpoint

The simulation endpoint allows the project to run without carrying the hardware prototype during every demonstration.

## No Unnecessary LLM or RAG Layer

The project does not add an LLM, RAG or AI Agent only for buzzwords.

A healthcare RAG system would require:

- Trusted clinical documents
- Medical guidelines
- Citation handling
- Safety controls
- Clinical validation

Since the current project does not contain this verified knowledge base, adding a basic chatbot would not improve the core engineering quality.

---

# 18. Project Strengths

EPIGUARD AI demonstrates multiple engineering areas in one project:

- Embedded hardware prototype
- Sensor-based monitoring
- Backend API development
- Database integration
- Machine Learning model deployment
- ECG signal classification
- Frontend dashboard development
- Risk visualization
- Alert generation
- Documentation and architecture planning

The uniqueness of the project is not only the XGBoost model.

The main strength is the combination of:

```text
Hardware
+ Backend
+ Database
+ Machine Learning
+ Dashboard
```

into one healthcare monitoring platform.

---

# 19. Current Limitations

The current project has the following limitations:

- Physical hardware is not yet connected continuously to the backend
- Current live dashboard readings can be simulated
- Current PCB does not contain an ECG sensor
- ECG prediction requires CSV upload
- Live ECG segmentation is not implemented
- The ECG model is not clinically validated
- The system is a college prototype, not a medical device
- Authentication and authorization are not implemented
- Doctor, patient and caregiver roles are not implemented
- The application currently supports a single-user demo
- Mobile application is not implemented
- SMS and email emergency alerts are not implemented
- The current risk rules are demonstration rules, not clinical guidelines

These limitations are documented clearly to avoid overstating the system's capabilities.

---

# 20. Future Improvements

Recommended next steps:

## Hardware

- Connect the ESP32 to the FastAPI backend
- Send readings over Wi-Fi
- Integrate an ECG sensor
- Design a compact wearable enclosure
- Improve battery management

## Signal Processing

- ECG noise filtering
- Baseline wander removal
- R-peak detection
- Heartbeat segmentation
- Beat normalization
- Conversion to 187-sample format

## Software

- JWT authentication
- Patient, doctor and caregiver roles
- Patient history
- Downloadable ECG reports
- Doctor dashboard
- Alert acknowledgement
- Mobile-responsive interface

## AI and Machine Learning

- Add SHAP-based model explanations
- Test additional models
- Perform cross-validation
- Track precision, recall and F1-score
- Add model versioning
- Monitor prediction drift
- Train with additional ECG datasets

## Deployment

- Dockerize frontend and backend
- Deploy backend on Render or Railway
- Deploy frontend on Vercel
- Move database to PostgreSQL
- Add CI/CD using GitHub Actions

## Alerts

- Email notifications
- SMS notifications
- Caregiver emergency alerts
- Push notifications

---

# 21. Target Production Architecture

```text
Wearable Device
        │
        ├── MAX30102
        ├── MPU6050
        └── ECG Sensor
        │
        ▼
ESP32 Firmware
        │
        ▼
Wi-Fi / Secure API Communication
        │
        ▼
FastAPI Backend
        │
        ├── Authentication
        ├── Sensor Processing
        ├── ECG Signal Processing
        ├── Risk Engine
        ├── Alert Service
        └── Model Inference
        │
        ▼
PostgreSQL Database
        │
        ├── Patients
        ├── Doctors
        ├── Sensor History
        ├── ECG Predictions
        └── Alerts
        │
        ▼
React Web Dashboard
        │
        ├── Patient View
        ├── Doctor View
        ├── Caregiver View
        └── Admin View
        │
        ▼
Email / SMS / Push Notifications
```

---

# 22. Project Evolution

```text
Version 1
Hardware PCB Prototype
        │
        ▼
Version 2
FastAPI Backend and Database
        │
        ▼
Version 3
React Live Monitoring Dashboard
        │
        ▼
Version 4
MIT-BIH ECG Model Training
        │
        ▼
Version 5
XGBoost ECG Prediction API
        │
        ▼
Version 6
ECG Upload and Risk Report
        │
        ▼
Future Version
Live ECG Sensor Integration
```

THANKYOU
