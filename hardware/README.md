# Hardware – Epiguard AI

The hardware prototype collects physiological data using an ESP32 and multiple biomedical sensors. These readings are transmitted to the backend, where they are stored and visualized on the dashboard.

---

## Hardware Components

- ESP32 Development Board
- MAX30102 Pulse Oximeter Sensor
- MPU6050 Accelerometer & Gyroscope
- SIM800L GSM Module *(optional for future SMS alerts)*

---

## Current Hardware Capabilities

The current prototype measures:

- Heart Rate
- Blood Oxygen (SpO₂)
- Body Motion / Fall Detection

These readings are sent to the backend for live monitoring and rule-based health risk estimation.

---

## Wiring

Both sensors communicate using the I²C protocol.

| Sensor Pin | ESP32 Pin |
|------------|-----------|
| VCC        | 3.3V      |
| GND        | GND       |
| SDA        | GPIO 21   |
| SCL        | GPIO 22   |

Both the **MAX30102** and **MPU6050** share the same I²C bus while using different device addresses.

---

## Firmware

Open the firmware file:

```
esp32_sketch.ino
```

Install the required Arduino libraries:

- SparkFun MAX3010x Library
- MPU6050 Library
- Wire Library

Select:

- ESP32 Board
- Correct COM Port

Upload the sketch to the ESP32.

---

## Sending Data to the Backend

Install dependencies:

```bash
pip install pyserial requests
```

Run:

```bash
python serial_bridge.py --port COM5
```

The bridge reads sensor values from the ESP32 serial port and sends them to:

```
http://localhost:8000/readings/
```

---

## Current System Workflow

```
ESP32
      │
      ▼
MAX30102 + MPU6050
      │
      ▼
Serial Bridge
      │
      ▼
FastAPI Backend
      │
      ▼
SQLite Database
      │
      ▼
React Dashboard
```

---

## Current Limitations

- SpO₂ uses a simplified estimation suitable for demonstrations.
- ECG acquisition is **not yet implemented** in hardware.
- SIM800L integration is planned but currently disabled.

---

## Future Hardware Roadmap

- AD8232 ECG Sensor Integration
- ADS1292R Medical ECG Module
- Continuous ECG Streaming
- Real-time AI Prediction
- GSM Emergency SMS Alerts
- Battery Powered Wearable Prototype

---

## Disclaimer

This hardware prototype is intended for educational and research purposes only and is not a certified medical device.
