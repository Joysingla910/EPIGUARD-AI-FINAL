"""
Reads CSV lines from the ESP32 over USB serial and forwards each one to the
backend's /readings/ endpoint.

Expected line format from esp32_sketch.ino:
    heart_rate,spo2,accel_x,accel_y,accel_z

Usage:
    python serial_bridge.py --port COM5
    python serial_bridge.py --port /dev/ttyUSB0 --baud 115200 --api http://localhost:8000
"""
import argparse
import time
import serial
import requests

parser = argparse.ArgumentParser()
parser.add_argument("--port", required=True, help="Serial port, e.g. COM5 or /dev/ttyUSB0")
parser.add_argument("--baud", type=int, default=115200)
parser.add_argument("--api", default="http://localhost:8000", help="Backend base URL")
args = parser.parse_args()


def parse_line(line: str):
    parts = line.strip().split(",")
    if len(parts) != 5:
        return None
    try:
        hr, spo2, ax, ay, az = map(float, parts)
    except ValueError:
        return None
    return {
        "heart_rate": hr,
        "spo2": spo2,
        "accel_x": ax,
        "accel_y": ay,
        "accel_z": az,
    }


def main():
    print(f"Connecting to {args.port} @ {args.baud} baud...")
    ser = serial.Serial(args.port, args.baud, timeout=2)
    time.sleep(2)  # let ESP32 reset after serial connect
    print(f"Forwarding readings to {args.api}/readings/")

    while True:
        raw = ser.readline().decode("utf-8", errors="ignore")
        if not raw:
            continue

        payload = parse_line(raw)
        if payload is None:
            print(f"[skip] unparseable line: {raw.strip()}")
            continue

        try:
            resp = requests.post(f"{args.api}/readings/", json=payload, timeout=5)
            resp.raise_for_status()
            data = resp.json()
            print(f"OK  hr={payload['heart_rate']} spo2={payload['spo2']}  risk={data.get('risk_score')}")
        except requests.RequestException as e:
            print(f"[error] failed to POST reading: {e}")


if __name__ == "__main__":
    main()
