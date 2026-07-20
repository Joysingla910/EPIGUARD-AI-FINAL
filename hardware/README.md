# Hardware — Epiguard AI

## Components
- ESP32 dev board
- MAX30105/MAX30102 (heart rate + IR sensor)
- MPU6050 (accelerometer + gyroscope)
- SIM800L (GSM module, for SMS alerts — optional, not wired into firmware yet)

## Wiring (I2C, shared bus)
| Sensor pin | ESP32 pin |
|------------|-----------|
| VCC        | 3.3V      |
| GND        | GND       |
| SDA        | GPIO 21   |
| SCL        | GPIO 22   |

Both MAX30102 and MPU6050 share the same I2C bus (different addresses), so both connect
to the same SDA/SCL pins.

## Flashing the firmware
1. Open `esp32_sketch.ino` in Arduino IDE
2. Install libraries: `MAX30105` (SparkFun), `MPU6050` (Electronic Cats), via Library Manager
3. Select your ESP32 board + correct COM port
4. Upload

## Bridging to the backend
Once flashed, run on your laptop (with backend already running):
```bash
pip install pyserial requests
python serial_bridge.py --port COM5
```
This reads each sensor line and POSTs it to `http://localhost:8000/readings/`.

## Note on SpO2
The firmware currently estimates SpO2 with a placeholder formula for demo purposes.
A real SpO2 measurement needs the red+IR ratio algorithm (SparkFun's `spo2_algorithm.h`) —
listed in the project roadmap, be upfront about this if asked.
